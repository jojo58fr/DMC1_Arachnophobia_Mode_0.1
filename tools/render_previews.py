"""Render static DMC1 PC meshes from a local original archive; never exports models.

Usage: python tools/render_previews.py --archive path/to/dmc1-0.nbz.arachno-backup
Requires Pillow. Reads only the two hash-checked models in patch.json.
These are untextured mesh previews, not screenshots or animated poses.
"""
import argparse
import json
import math
import struct
import sys
import zipfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import installer


def meshes(data):
    # PC EMD section 0: a 16-byte header, 24-byte object records,
    # 56-byte mesh descriptors, and 64-bit section-relative array offsets.
    base = struct.unpack_from('<I', data, 4)[0]
    result = []
    for index in range(data[base]):
        record = base + 16 + index * 24
        count = data[record]
        descriptor = base + struct.unpack_from('<Q', data, record + 8)[0]
        for part in range(count):
            at = descriptor + part * 56
            n = struct.unpack_from('<H', data, at)[0]
            po, no, uo, bo, wo = [base + x for x in struct.unpack_from('<5Q', data, at + 8)]
            if not all(0 <= p < len(data) for p in (po, no, uo, bo, wo)):
                raise ValueError('Invalid array offset')
            if po + n * 12 > len(data) or wo + n * 2 > len(data):
                raise ValueError('Array exceeds model size')
            vertices = [struct.unpack_from('<3f', data, po + k * 12) for k in range(n)]
            flags = struct.unpack_from('<' + 'H' * n, data, wo)
            for k in range(2, n):
                if not flags[k] & 0x8000:
                    triangle = vertices[k-2:k+1]
                    if all(math.isfinite(c) for v in triangle for c in v):
                        result.append(triangle)
    if not result:
        raise ValueError('No visible triangles')
    return result


def font(size):
    for name in ('C:/Windows/Fonts/segoeui.ttf', 'DejaVuSans.ttf'):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default()


def projected(v):
    x, y, z = v
    return (0.83*x - 0.56*z, -0.3*x - 0.9*y - 0.44*z, 0.5*x - 0.43*y + 0.74*z)


def render(triangles, path, title, caption, color):
    width, height = 1400, 1000
    im = Image.new('RGB', (width, height), '#101722')
    draw = ImageDraw.Draw(im)
    projected_tris = [[projected(v) for v in triangle] for triangle in triangles]
    points = [v for triangle in projected_tris for v in triangle]
    low = [min(v[i] for v in points) for i in range(2)]
    high = [max(v[i] for v in points) for i in range(2)]
    scale = min(1160/max(high[0]-low[0], 1), 650/max(high[1]-low[1], 1))
    cx, cy = [(a+b)/2 for a,b in zip(low,high)]
    for triangle in sorted(projected_tris, key=lambda tri: sum(v[2] for v in tri)):
        a, b, c = triangle
        u = [b[i]-a[i] for i in range(3)]
        v = [c[i]-a[i] for i in range(3)]
        normal = (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
        length = math.sqrt(sum(x*x for x in normal))
        if length < 1e-8:
            continue
        shade = 0.36 + 0.64*abs(sum(x*y for x,y in zip(normal,(-0.3,-0.5,0.81)))/length)
        rgb = tuple(min(255, int(c*shade)) for c in color)
        xy = [(700+(v[0]-cx)*scale, 540+(v[1]-cy)*scale) for v in triangle]
        draw.polygon(xy, fill=rgb)
    draw.text((64, 42), title, fill='#f1f5fb', font=font(42))
    draw.text((64, 105), caption, fill='#a8b7cc', font=font(24))
    draw.text((64, 904), 'Static mesh preview / Aperçu statique du maillage — no textures or animation', fill='#a8b7cc', font=font(22))
    draw.text((64, 942), 'Arachnophobia mode · TakuDev | Game assets: respective rights holders', fill='#71859e', font=font(20))
    path.parent.mkdir(parents=True, exist_ok=True)
    im.save(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive', type=Path, required=True)
    parser.add_argument('--out', type=Path, default=Path('docs/images'))
    args = parser.parse_args()
    manifest = json.loads(installer.PATCH.read_text(encoding='utf8'))
    with zipfile.ZipFile(args.archive) as z:
        for name, model in installer.targets(z, manifest).items():
            original = z.read(name)
            replacement = installer.patch_model(original, model)
            stem = Path(name).stem
            for state, data, color in [('original', original, (173,188,207)), ('replacement', replacement, (255,96,44))]:
                tris = meshes(data)
                render(tris, args.out / f'{stem}-{state}.png',
                       f'{stem}.emd — {state}',
                       'Geometry read from the local game archive / Géométrie lue dans l’archive locale', color)
                print(stem, state, len(tris), 'visible triangles')


if __name__ == '__main__':
    main()
