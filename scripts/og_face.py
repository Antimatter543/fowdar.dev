"""Swap the avatar circle on public/og-card.png for the face photo.

The 1200x630 social card (renamed from og-image.png on 14 Dec 2026 so caches refetch) (Google result thumbnail, link previews) used to show the
old galaxy avatar. This pastes a circular crop of images/hero-snow-selfie.webp into
the same circle (centre 207.5,314.5, 224 px across) and redraws the gold ring.
Run from the repo root: python3 scripts/og_face.py
"""
from PIL import Image, ImageDraw

CX, CY, D, RING = 207.5, 314.5, 224, (137, 111, 79)
SS = 4  # supersample for smooth edges

card = Image.open('public/og-card.png').convert('RGB')
face = Image.open('public/images/hero-snow-selfie.webp').convert('RGB')
# Square crop centred on the face (photo is 600x750, face sits in the upper middle).
face = face.crop((40, 60, 560, 580)).resize((D * SS, D * SS), Image.LANCZOS)

mask = Image.new('L', (D * SS, D * SS), 0)
ImageDraw.Draw(mask).ellipse((0, 0, D * SS - 1, D * SS - 1), fill=255)
ring = Image.new('RGBA', (D * SS, D * SS), (0, 0, 0, 0))
ImageDraw.Draw(ring).ellipse((0, 0, D * SS - 1, D * SS - 1), outline=RING + (255,), width=2 * SS)

face = face.resize((D, D), Image.LANCZOS)
mask = mask.resize((D, D), Image.LANCZOS)
ring = ring.resize((D, D), Image.LANCZOS)
x0, y0 = round(CX - D / 2), round(CY - D / 2)
card.paste(face, (x0, y0), mask)
card.paste(ring, (x0, y0), ring)
card.save('public/og-card.png', optimize=True)
print('wrote public/og-card.png')
