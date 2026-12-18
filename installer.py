"""Arachnophobia mode by TakuDev: reversible DMC1 Steam model patch."""
import argparse, base64, hashlib, json, os, shutil, struct, tempfile, zipfile
from pathlib import Path
DEFAULT = Path(r"C:\Program Files (x86)\Steam\steamapps\common\Devil May Cry HD Collection\data\dmc1\dmc1-0.nbz")
PATCH = Path(__file__).with_name("patch.json")
def sha(data):
    return hashlib.sha256(data).hexdigest()
def file_sha(path):
    with path.open('rb') as f:
        h=hashlib.sha256()
        for block in iter(lambda:f.read(1024*1024),b''):h.update(block)
    return h.hexdigest()
def targets(z, manifest):
    result={}
    for m in manifest['models']:
        expected='emd/'+m['name'].lower()
        matches=[i for i in z.infolist() if i.filename.replace('\\','/').lower().strip('/')==expected]
        if len(matches)!=1:
            raise ValueError(f"{expected}: absent ou duplique dans l'archive.")
        result[matches[0].filename]=m
    return result
def patch_model(data,m):
    if len(data)!=m['size'] or sha(data)!=m['before']:
        raise ValueError(f"{m['name']}: version inconnue; aucune modification.")
    b=bytearray(data)
    for op in m['ops']:
        o=op['offset']
        if 'hide' in op:
            if o<0 or o+op['hide']*2>len(b):raise ValueError('Offset invalide.')
            for k in range(op['hide']):
                p=o+k*2
                v=struct.unpack_from('<H',b,p)[0]
                struct.pack_into('<H',b,p,v|0x8000)
        else:
            d=base64.b64decode(op['data'],validate=True)*op.get('repeat',1)
            if o<0 or o+len(d)>len(b):raise ValueError('Offset invalide.')
            b[o:o+len(d)]=d
    if sha(b)!=m['after']:raise ValueError('Verification de modele echouee.')
    return b
def inspect(path, manifest, mode):
    with zipfile.ZipFile(path) as z:
        mm=targets(z,manifest)
        for name,m in mm.items():
            if sha(z.read(name))!=m[mode]:
                raise ValueError(f"{name}: empreinte inattendue.")
        return [(i.filename,i.CRC,i.file_size) for i in z.infolist() if i.filename not in mm]
def install(path, manifest):
    backup=path.with_name(path.name+'.arachno-backup')
    if backup.exists():raise ValueError('Sauvegarde deja presente. Restaure avant de reinstaller.')
    original_hash=file_sha(path)
    original_entries=inspect(path,manifest,'before')
    free=shutil.disk_usage(path.parent).free
    if free < path.stat().st_size*3+100*1024*1024:
        raise ValueError('Espace libre insuffisant (environ 3 fois la taille de l archive necessaire).')
    fd,tmp=tempfile.mkstemp(prefix='arachno-',suffix='.nbz.tmp',dir=path.parent)
    os.close(fd);tmp=Path(tmp)
    try:
        print('Reconstruction de la copie temporaire (cela peut prendre quelques minutes)...',flush=True)
        with zipfile.ZipFile(path) as old, zipfile.ZipFile(tmp,'w',allowZip64=True) as new:
            mm=targets(old,manifest)
            new.comment=old.comment
            for info in old.infolist():
                if info.filename in mm:
                    new.writestr(info,patch_model(old.read(info),mm[info.filename]))
                elif info.is_dir():
                    new.writestr(info,b'')
                else:
                    with old.open(info) as src,new.open(info,'w',force_zip64=info.file_size>=2**31) as dst:
                        shutil.copyfileobj(src,dst,length=1024*1024)
        if inspect(tmp,manifest,'after')!=original_entries:
            raise ValueError('Un fichier non cible ne correspond plus.')
        with zipfile.ZipFile(tmp) as z:
            broken=z.testzip()
            if broken:raise ValueError(f'CRC invalide: {broken}')
        if file_sha(path)!=original_hash:raise ValueError('Archive source modifiee durant la preparation.')
        print('Creation de la sauvegarde originale...',flush=True)
        # Exclusive destination; never overwrite existing backup.
        created=False
        try:
            with backup.open('xb') as dst:
                created=True
                with path.open('rb') as src:shutil.copyfileobj(src,dst,length=1024*1024)
            if file_sha(backup)!=original_hash:raise ValueError('Verification de la sauvegarde echouee.')
        except Exception:
            if created:backup.unlink(missing_ok=True)
            raise
        if file_sha(path)!=original_hash:raise ValueError('Archive source modifiee; sauvegarde conservee.')
        os.replace(tmp,path)
        print('Patch installe. Sauvegarde originale :',backup)
    finally:
        tmp.unlink(missing_ok=True)
def restore(path,manifest):
    backup=path.with_name(path.name+'.arachno-backup')
    if not backup.is_file():raise ValueError('Aucune sauvegarde trouvee.')
    inspect(backup,manifest,'before')
    inspect(path,manifest,'after') # avoid undoing a later update or mod
    os.replace(backup,path)
    print('Archive originale restauree.')
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--archive',type=Path)
    parser.add_argument('--action',choices=['install','restore','check'])
    a=parser.parse_args()
    manifest=json.loads(PATCH.read_text(encoding='utf8'))
    path=a.archive or DEFAULT
    action=a.action
    if a.archive is None and not path.is_file():
        path=Path(input('Chemin complet de dmc1-0.nbz : ').strip().strip('"'))
    if action is None:
        print('DMC1 - Arachnophobia mode 0.1 - TakuDev\nArchive :',path)
        print('Ferme le jeu avant toute operation.\n1 : Installer\n2 : Restaurer\n3 : Quitter')
        action={'1':'install','2':'restore'}.get(input('Choix : ').strip())
        if action is None:return
        if input('Confirmer (O/N) : ').strip().upper()!='O':return
    if not path.is_file():raise ValueError('Archive introuvable.')
    if action=='install':install(path,manifest)
    elif action=='restore':restore(path,manifest)
    else:
        inspect(path,manifest,'before')
        print('Archive compatible avec Arachnophobia mode.')
if __name__=='__main__':
    try:main()
    except Exception as e:
        print('ERREUR :',e)
        raise SystemExit(1)
