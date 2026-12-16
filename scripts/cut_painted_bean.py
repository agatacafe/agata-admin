"""Cut the painted agate bean out of the packaging artwork into a transparent PNG.

Alpha comes from each pixel's colour distance to the olive background, limited to
a tilted ellipse around the bean so the cream lettering stays out. Edge pixels are
un-mixed from the olive so no green fringe shows on cream or dark backgrounds.

The committed agata-bean-painted.png was cut from the earlier wordmark artwork
(olive #7A7F5E, bean centre (593, 904), semi-axes 134 x 179 px, tilt 16.7°). To re-cut from
the real front sticker, set bg to its olive #67733F and measure the bean again in that image.
"""
import math
import sys

import numpy as np
from PIL import Image

src, out = sys.argv[1], sys.argv[2]
img = np.asarray(Image.open(src).convert("RGB")).astype(float)
H, W, _ = img.shape
bg = np.array([0x7A, 0x7F, 0x5E], float)

# Bean geometry measured earlier from this image (centre, semi-axes, tilt).
cx, cy, rx, ry, tilt = 593, 904, 134, 179, math.radians(16.7)
ys, xs = np.mgrid[0:H, 0:W].astype(float)
dx, dy = xs - cx, ys - cy
u = dx * math.cos(tilt) + dy * math.sin(tilt)
v = -dx * math.sin(tilt) + dy * math.cos(tilt)
ellipse = (u / (rx * 1.12)) ** 2 + (v / (ry * 1.10)) ** 2 <= 1.0

dist = np.sqrt(((img - bg) ** 2).sum(axis=2))
lo, hi = 18.0, 70.0                      # below lo: background, above hi: fully bean
alpha = np.clip((dist - lo) / (hi - lo), 0, 1) * ellipse

# Keep only the main connected blob (drop stray specks inside the ellipse).
solid = alpha > 0.5
from collections import deque
seen = np.zeros_like(solid)
start = (int(cy), int(cx))
assert solid[start], "centre is not bean"
q = deque([start]); seen[start] = True
while q:
    y, x = q.popleft()
    for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
        if 0 <= ny < H and 0 <= nx < W and solid[ny, nx] and not seen[ny, nx]:
            seen[ny, nx] = True; q.append((ny, nx))
# Fill holes (bright highlights inside the bean count as bean).
inside = np.zeros_like(seen)
for y in range(H):
    row = np.nonzero(seen[y])[0]
    if row.size:
        inside[y, row.min():row.max() + 1] = True
grow = inside.copy()
for _ in range(3):  # allow the soft edge just outside the solid blob
    g = grow.copy()
    g[1:, :] |= grow[:-1, :]; g[:-1, :] |= grow[1:, :]; g[:, 1:] |= grow[:, :-1]; g[:, :-1] |= grow[:, 1:]
    grow = g
alpha = np.where(inside, 1.0, alpha * grow)

# Un-mix the olive from partially transparent edge pixels.
a = alpha[..., None]
fg = np.where(a > 0.02, (img - (1 - a) * bg) / np.maximum(a, 1e-3), 0)
fg = np.clip(fg, 0, 255)

ys_, xs_ = np.nonzero(alpha > 0.01)
pad = 4
y0, y1 = max(ys_.min() - pad, 0), min(ys_.max() + pad + 1, H)
x0, x1 = max(xs_.min() - pad, 0), min(xs_.max() + pad + 1, W)
rgba = np.dstack([fg, alpha * 255])[y0:y1, x0:x1].round().astype(np.uint8)
Image.fromarray(rgba, "RGBA").save(out, optimize=True)
print("saved", out, rgba.shape[1], "x", rgba.shape[0])
