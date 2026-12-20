"""Crop a 1024 px Hollow Crown unit render to the in-game head-and-shoulders portrait.

Usage:
  python3 make_portrait.py RENDER.png OUT.webp [--box X0 Y0 X1 Y1] [--preview PREVIEW.png]

--box is the square crop in render pixels. Start from the default (230, 75, 750, 595), look at the
preview, and adjust until the head, the headgear and the top of the signature prop fit with a little
room. Grimble used (262, 80, 762, 580); Aldric used (215, 75, 765, 625).
The portrait is 256 x 256 WebP with transparency; the game draws the faction background behind it.
"""
import argparse
from PIL import Image

p = argparse.ArgumentParser()
p.add_argument('render')
p.add_argument('out')
p.add_argument('--box', nargs=4, type=int, default=[230, 75, 750, 595])
p.add_argument('--preview')
a = p.parse_args()

x0, y0, x1, y1 = a.box
if x1 - x0 != y1 - y0:
    raise SystemExit(f'--box must be square: {x1 - x0} x {y1 - y0}')
im = Image.open(a.render).convert('RGBA')
crop = im.crop((x0, y0, x1, y1)).resize((256, 256), Image.LANCZOS)
crop.save(a.out, quality=90, method=6)
if a.preview:
    # on a dark faction-like background, so white parts (halos, armour) stay visible
    bg = Image.new('RGBA', crop.size, (43, 42, 64, 255))
    bg.alpha_composite(crop)
    bg.save(a.preview)
print('portrait', a.out, crop.size)
