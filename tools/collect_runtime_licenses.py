"""Collect notices for the actual Python/Tk/PyInstaller used to build the EXE."""
import importlib.metadata
import shutil
import sys
from pathlib import Path

out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)
base = Path(sys.base_prefix)
python_license = base / 'LICENSE.txt'
if not python_license.is_file():
    raise SystemExit('Python LICENSE.txt is missing from this build environment')
shutil.copy2(python_license, out / 'Python.txt')
for license_path in (base / 'tcl').rglob('license.terms'):
    relative = license_path.relative_to(base / 'tcl')
    name = '-'.join(relative.parts).replace('.terms', '.txt')
    shutil.copy2(license_path, out / name)
dist = importlib.metadata.distribution('pyinstaller')
for item in dist.files:
    if str(item).replace('\\', '/').endswith('licenses/COPYING.txt'):
        shutil.copy2(dist.locate_file(item), out / 'PyInstaller.txt')
        break
else:
    raise SystemExit('PyInstaller license not found')
shutil.copy2(Path(__file__).resolve().parents[1] / 'docs/third-party-licenses/Tcl.txt', out / 'Tcl.txt')
print('Collected runtime licenses:', ', '.join(p.name for p in out.iterdir()))
