# Draws the right-screen picture, upright as you see it on the keyboard:
# 68 px wide x 140 px tall (the battery/connection icons sit above it).
# 1 = white (screen background), 0 = black ink.
import math, sys
from PIL import Image, ImageDraw

W, H = 68, 140
HZ = 88                       # horizon y
img = Image.new("1", (W, H), 1)
d = ImageDraw.Draw(img)

# stars + sparkles
for x, y in [(6,6),(20,14),(40,4),(58,10),(12,30),(52,26),(30,20),(62,40),(4,46),(48,8)]:
    d.point((x, y), 0)
for x, y in [(14,18),(56,20),(36,34)]:
    d.point([(x,y),(x-1,y),(x+1,y),(x,y-1),(x,y+1)], 0)

# sun with retro stripes
cx, cy, r = 34, 68, 24
for y in range(cy - r, HZ):
    dy = y - cy
    if abs(dy) > r: continue
    half = int(math.sqrt(r*r - dy*dy))
    d.line([(cx-half, y), (cx+half, y)], 0)
for gy, gh in [(64,1),(68,1),(72,2),(77,2),(82,2)]:
    d.rectangle([cx-r-1, gy, cx+r+1, gy+gh-1], 1)

# mountains in front of the sun's lower edge
def mountain(pts): d.polygon(pts, fill=1, outline=0)
mountain([(0,HZ),(8,74),(14,80),(20,70),(30,HZ)])
mountain([(40,HZ),(50,72),(56,78),(64,68),(67,72),(67,HZ)])
for x0,y0,x1,y1 in [(20,70,24,80),(8,74,10,82),(64,68,65,76),(50,72,52,80)]:
    d.line([(x0,y0),(x1,y1)],0)

# horizon
d.line([(0,HZ),(W-1,HZ)], 0)

# perspective grid
vx = cx
for i in range(-5, 6):
    d.line([(vx + i*3, HZ+1), (vx + i*16, H-1)], 0)
y, step = HZ + 3, 3
while y < H:
    d.line([(0, y), (W-1, y)], 0)
    step += 2
    y += step

# palm trees on both edges
def palm(x, base, h, lean):
    for t in range(h):
        px = x + int(lean * (t/h)**2)
        d.line([(px, base-t), (px+1, base-t)], 0)
    tx, ty = x + lean, base - h
    for ang, ln in [(-160,11),(-125,9),(-90,6),(-55,9),(-20,11),(-190,8),(10,8)]:
        a = math.radians(ang)
        pts = [(tx + s*math.cos(a), ty + s*math.sin(a) + (s*s)/(ln*1.6)) for s in range(ln)]
        d.line(pts, 0)
        d.line([(p[0], p[1]+1) for p in pts[:ln//2]], 0)
    d.ellipse([tx-1, ty-1, tx+2, ty+2], 0)
# palm(5, H-1, 84, 5)   # too crowded on a 68px-wide screen
# palm(61, H-1, 74, -5)

img.save(sys.argv[1] if len(sys.argv) > 1 else "synthwave.png")
