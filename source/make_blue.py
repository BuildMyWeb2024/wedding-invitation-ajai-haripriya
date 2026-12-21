"""Builds the sky-blue edition (served at /blue) from the same source as the pink site.
Usage: python3 make_blue.py <img_dir> <audio> <index.src.html> <out.html>
Every pink / magenta / rose colour (hex, %23hex in data-URIs, rgb/rgba) is hue-shifted to sky blue; gold, white and greens stay."""
import re, sys, os, colorsys, subprocess, tempfile
img_dir, audio, src, out = sys.argv[1:5]
s = open(src, encoding="utf-8").read()
def conv(r, g, b):
    h, l, sat = colorsys.rgb_to_hls(r/255, g/255, b/255); H = h*360; S = sat*100; L = l*100
    nh = None
    if S >= 8 and L <= 99.5:
        if 300 <= H < 339: nh = 204
        elif (H >= 339 or H <= 10) and L >= 90: nh = 204
        elif (H >= 345 or H <= 10) and S <= 40: nh = 210
        elif 339 <= H <= 350 and S >= 60 and 50 <= L <= 72: nh = 204
        elif 339 <= H <= 350 and S >= 60 and L < 35: nh = 204
        elif 12 <= H <= 30 and L >= 93 and S >= 60: nh = 202; S = min(S, 70)
    if nh is None: return (r, g, b)
    r2, g2, b2 = colorsys.hls_to_rgb(nh/360, L/100, S/100)
    return (round(r2*255), round(g2*255), round(b2*255))
def hexsub(m):
    pre, h = m.group(1), m.group(2)
    if len(h) == 3: h = "".join(c*2 for c in h)
    r, g, b = conv(int(h[0:2],16), int(h[2:4],16), int(h[4:6],16))
    return "%s%02x%02x%02x" % (pre, r, g, b)
s = re.sub(r"(#|%23)([0-9a-fA-F]{6})\b", hexsub, s)
def rgbsub(m):
    r, g, b = conv(int(m.group(2)), int(m.group(3)), int(m.group(4)))
    return "%s%d,%d,%d" % (m.group(1), r, g, b)
s = re.sub(r"(rgba?\()(\d+),\s*(\d+),\s*(\d+)", rgbsub, s)
s = s.replace('<html lang="en">', '<html lang="en" data-theme="blue">', 1)
# the two event illustrations are images: shift their pink / rose / red tones to sky blue (skin, gold and greens stay)
import shutil, glob
from PIL import Image
import numpy as np
work = tempfile.mkdtemp(); img2 = os.path.join(work, "img"); shutil.copytree(img_dir, img2)
for f in glob.glob(os.path.join(img2, "ev_*.webp")):
    im = Image.open(f).convert("RGBA"); a = np.asarray(im).astype(np.float32); rgb = a[..., :3]/255
    mx = rgb.max(-1); mn = rgb.min(-1); d = mx - mn + 1e-6; r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    h = np.where(mx == r, ((g-b)/d) % 6, np.where(mx == g, (b-r)/d + 2, (r-g)/d + 4))*60; sat = d/(mx + 1e-6)
    pink = (((h >= 318) | (h <= 14)) & (sat > .08)) | ((h > 14) & (h <= 26) & (sat > .08) & (sat < .2))   # rose / pink / red / pale peach; skin is more saturated
    w = np.clip((sat - .07)/.1, 0, 1)*pink
    hsv_h = np.where(pink, 204, h); S = np.where(pink, np.minimum(sat*1.1 + .03, .78), sat)
    # back to rgb
    H6 = hsv_h/60; c = mx*S; x = c*(1 - np.abs(H6 % 2 - 1)); m = mx - c
    z = np.zeros_like(c); idx = np.floor(H6).astype(int) % 6
    R = np.choose(idx, [c, x, z, z, x, c]); G = np.choose(idx, [x, c, c, x, z, z]); B = np.choose(idx, [z, z, x, c, c, x])
    nrgb = np.stack([R + m, G + m, B + m], -1); nrgb = rgb*(1 - w[..., None]) + nrgb*w[..., None]
    a[..., :3] = np.clip(nrgb*255, 0, 255); Image.fromarray(a.astype(np.uint8), "RGBA").save(f, "WEBP", quality=88, method=4)
img_dir = img2
tmp = os.path.join(tempfile.mkdtemp(), "blue.src.html"); open(tmp, "w", encoding="utf-8").write(s)
here = os.path.dirname(os.path.abspath(__file__))
subprocess.check_call([sys.executable, "-I", os.path.join(here, "build.py"), img_dir, audio, tmp, out])
