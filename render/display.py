"""The film of the bare screen: a process seen on a display from a hand's breadth away, with nothing of the application around it.
python render/display.py <graded frames of the process> <folder for the frames> [first,last]
Everything is geometry: the screen is a plane, so the picture is laid on it exactly and the gaps between its pixels are drawn in the same perspective."""
import math, os, sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
W, H, LAST = 1600, 900, int(os.environ.get("LAST", 144)); CELLS, STEP, DEEP = 380, 2, .62  # pixels across the screen, how many of them one square stands for, how dark the gaps are
ZOOM, MX, MY = .85, 916, 422  # the part of the shot that is kept
EDGE = (.10, .14, .18, .22, .26, .30, .36, .42), (.36, .42, .51, .63, .79, .92, .98, 1)  # it darkens towards its left side
FOCAL = 39 / 36 * 1600; A, B = np.array((-.80, -14.6, .70)), np.array((.30, -13.8, .40))


def turn(a, axis):
    c, s = math.cos(a), math.sin(a); return np.array({"x": [[1, 0, 0], [0, c, -s], [0, s, c]], "z": [[c, -s, 0], [s, c, 0], [0, 0, 1]]}[axis])


R = turn(math.radians(-4), "z") @ turn(math.radians(1), "x"); ahead = np.array((-.20, 14.2, 0)); ahead = ahead / np.linalg.norm(ahead); right = np.cross(ahead, (0, 0, 1)); right /= np.linalg.norm(right); up = np.cross(right, ahead)


def screen(f, x, y):
    """Where the point x, y of the film lies on the screen, 0 to 1 from the lower left, and how far away it is."""
    X, Y = MX + (x - W / 2) * ZOOM - 800, MY + (y - H / 2) * ZOOM - 450; c = A + (B - A) * f / LAST
    D = [ahead[i] + X / FOCAL * right[i] - Y / FOCAL * up[i] for i in range(3)]; n = R @ np.array((0, 1, 0.)); q = -(c @ n) / sum(D[i] * n[i] for i in range(3)); P = [c[i] + q * D[i] for i in range(3)]
    a, b = R @ np.array((1, 0, 0.)), R @ np.array((0, 0, 1.)); return (sum(P[i] * a[i] for i in range(3)) + 8) / 16, (sum(P[i] * b[i] for i in range(3)) + 5) / 10, q


def one(job):
    src, out = job; f = int(src.stem); im = Image.open(src).convert("RGB"); w, h = im.size; k = round(h * 1.6); im = im.crop(((w - k) // 2, 0, (w - k) // 2 + k, h))
    C = [(0, 0), (W, 0), (W, H), (0, H)]; M, V = [], []
    for x, y in C:
        u, v, _ = screen(f, x, y); u, v = u * k, (1 - v) * h; M += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]; V += [u, v]
    im = im.transform((W, H), Image.PERSPECTIVE, np.linalg.solve(np.array(M, float), np.array(V, float)), Image.BICUBIC); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); u, v, z = screen(f, xx, yy)
    soft = np.clip((u - .40) / .55, 0, 1) ** 1.3 * (1.2 + 1.6 * f / LAST); L = [np.asarray(im if r == 0 else im.filter(ImageFilter.GaussianBlur(r)), np.float32) for r in (0, 1, 2, 3)]; o = L[0]  # the right side leaves the focus
    for i in range(3): o = o + (L[i + 1] - o) * np.clip(soft - i, 0, 1)[..., None]
    top = o.max(2, keepdims=True); o = o * .88 / (1 + (top / 330) ** 3) * np.interp(u, *EDGE)[..., None]  # the glow keeps its colour and never burns out
    line = 0
    for q in (u * CELLS / STEP, v * CELLS * 10 / 16 / STEP):
        g = np.maximum(np.abs(np.gradient(q, axis=1)), np.abs(np.gradient(q, axis=0))); line = np.maximum(line, np.clip(.085 / g + .55 - np.abs(q - np.round(q)) / g, 0, 1))
    m = 1 - DEEP * line; Image.fromarray(np.clip(o * (m / m.mean())[..., None], 0, 255).round().astype(np.uint8)).save(out / src.name)


if __name__ == "__main__":
    src, out = map(Path, sys.argv[1:3]); a, b = map(int, sys.argv[3].split(",")) if len(sys.argv) > 3 else (1, 9999); out.mkdir(parents=True, exist_ok=True)
    with Pool(4) as p: p.map(one, [(f, out) for f in sorted(src.glob("*.png")) if a <= int(f.stem) <= b]); print(len(list(out.glob("*.png"))), "frames")
