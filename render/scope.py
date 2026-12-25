"""Turns filmed microscope frames into our own look: tight crop, cold shadows, grain. python -I scope.py <in> <out> [only]"""
import sys, os, numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageFilter
I, O = sys.argv[1:3]; F = sorted(os.listdir(I)); only = int(sys.argv[3]) if len(sys.argv) > 3 else None; os.makedirs(O, exist_ok=True)
def one(k):
    im = Image.open(f"{I}/{F[k]}").convert("RGB"); W, H = im.size; u = k / (len(F) - 1); s = .690 - .045 * u; w, h = W * s, H * s; x, y = W * (.030 + .010 * u), H * (.215 - .010 * u)
    im = im.transform((1600, 900), Image.EXTENT, (x, y, x + w, y + h), Image.BICUBIC); a = np.asarray(im, np.float32) / 255; b = np.asarray(im.filter(ImageFilter.GaussianBlur(26)), np.float32) / 255
    L = (a @ np.array((.3, .59, .11), np.float32))[..., None]; a = L + (a - L) * .30; a = np.clip((a - .05) / .90, 0, 1) ** 1.75; a = a * np.array((.70, .90, 1.0), np.float32); a = a + (1 - a) * np.array((.003, .012, .018), np.float32); a = 1 - (1 - a) * (1 - b ** 3 * .10)
    yy, xx = np.mgrid[0:900, 0:1600]; r = np.hypot((xx / 1600 - .46) * 1.05, (yy / 900 - .52) * .95); a *= (1 - np.clip(r - .20, 0, 1) ** 1.3 * 1.55)[..., None]
    a += np.random.default_rng(k).normal(0, .017, (900, 1600, 1)); Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).save(f"{O}/{k + 1:04}.png", compress_level=1)
list(ThreadPoolExecutor(6).map(one, range(len(F)) if only is None else [only]))
