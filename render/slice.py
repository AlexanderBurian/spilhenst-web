"""A thin section through a cell with bacteria inside it, as an electron microscope would show it. Drawn from noise and distance fields, frame by frame.
python -I slice.py <outdir> <width> <first> <step> <last>"""
import sys, os, math, time
import numpy as np
from PIL import Image, ImageFilter
OUT, W, A, ST, B = sys.argv[1], int(sys.argv[2]), *map(int, sys.argv[3:6]); H = W * 9 // 16; LAST = 144; N = 1024
F = np.float32

def field(seed, f0, bw):
    """Seamless noise whose detail sits around f0 cycles per tile."""
    r = np.random.default_rng(seed); k = np.fft.fftfreq(N) * N; K = np.hypot(*np.meshgrid(k, k)); a = np.fft.ifft2(np.fft.fft2(r.normal(size=(N, N))) * np.exp(-(np.log2(np.maximum(K, .5) / f0) / bw) ** 2)).real; return ((a - a.mean()) / a.std()).astype(F)
def take(t, x, y):
    """Read a tile at any place, blended between its points."""
    x = np.mod(x * N, N); y = np.mod(y * N, N); i = x.astype(np.int32); j = y.astype(np.int32); u = (x - i).astype(F); v = (y - j).astype(F); i %= N; j %= N; i2 = (i + 1) % N; j2 = (j + 1) % N
    return (t[j, i] * (1 - u) + t[j, i2] * u) * (1 - v) + (t[j2, i] * (1 - u) + t[j2, i2] * u) * v
def st(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
low, mid, fine, dust, big = field(1, 3, .7), field(2, 14, .8), field(3, 95, .7), field(4, 210, .6), field(5, 1.6, .5)

# the layout, in units of the picture height; the centre is 0,0
R = np.random.default_rng(11)
ORG = [(-.60, -.30, .27, .25, .2), (.36, -.33, .33, .22, -.3), (-.36, .40, .24, .15, .5), (.98, .32, .20, .16, .1), (-1.02, .22, .15, .20, 0), (.60, .52, .17, .10, .2)]
VOID = [(-.98, -.02, .15, .33, .15), (.90, -.10, .13, .17, -.5), (.84, .20, .19, .13, .6), (-.70, .10, .15, .13, .7), (-.34, -.17, .16, .11, -.9), (.13, .08, .30, .21, .4), (.05, .42, .30, .12, .1)]
HOST = [(3, 2), (2, 3), (3, 2), (4, 3), (5, 10), (6, 5), (0, 2)]
P = []
for v, n in HOST:
    x, y, a, b, r = VOID[v]
    for _ in range(n):
        t, q = R.uniform(0, 6.283), math.sqrt(R.uniform(0, 1)) * .62; u, w = q * a * math.cos(t), q * b * math.sin(t); c, s = math.cos(r), math.sin(r)
        P.append([x + u * c - w * s, y + u * s + w * c, R.uniform(.034, .046), R.uniform(1.12, 1.55), R.uniform(0, 3.14), v, R.uniform(0, 6.283), R.uniform(-1, 1)])
P = np.array(P); M = len(P); DIV = {12, 16, 20}  # these three divide during the shot

def swim():
    """Where every body is in every frame: each drifts by itself, pushes its neighbours away and stays inside its pocket."""
    p = P[:, :2].copy(); a = P[:, 4].copy(); out = []; sp = R.uniform(.6, 1.4, M)
    for f in range(-60, LAST + 1):
        t = f / 24; h = P[:, 6] + 1.3 * np.sin(t * .8 * sp + P[:, 7] * 3); p += .00095 * sp[:, None] * np.c_[np.cos(h), np.sin(h)]; a = a + .010 * P[:, 7] * np.cos(t * 1.1 + P[:, 6])
        for _ in range(6):
            rad = P[:, 2] * np.array([1 + (.62 * float(st(.10, .92, np.float64(max(f, 0) / LAST))) if i in DIV else 0) for i in range(M)]); d = p[:, None] - p[None]; q = np.hypot(d[..., 0], d[..., 1]) + np.eye(M); m = (rad[:, None] + rad[None]) * 1.13; o = np.clip(m - q, 0, None) * (1 - np.eye(M)); p += (d / q[..., None] * o[..., None]).sum(1) * .28
            for i in range(M):
                x, y, A_, B_, r = VOID[int(P[i, 5])]; c, s = math.cos(r), math.sin(r); u, w = p[i, 0] - x, p[i, 1] - y; X, Y = u * c + w * s, -u * s + w * c; A2, B2 = max(A_ * .93 - rad[i] * 1.22, .012), max(B_ * .93 - rad[i] * 1.22, .012); e = math.hypot(X / A2, Y / B2)
                if e > 1: X, Y = X / e, Y / e; p[i] = x + X * c - Y * s, y + X * s + Y * c
        if f >= 0: out.append((p.copy(), a.copy()))
    return out
PATH = swim()

def egg(x, y, o, wob, k=.10):
    X, Y, a, b, r = o; c, s = math.cos(r), math.sin(r); u, v = x - X, y - Y; p, q = u * c + v * s, -u * s + v * c; e = np.hypot(p / a, q / b); return (e - 1 + k * wob) * min(a, b)

def frame(f):
    t = f / 24; g = f / LAST; z = 1.10 - .10 * g; yy, xx = np.mgrid[0:H, 0:W].astype(F); x = (xx / H - W / H / 2) * z + .02 * g; y = (yy / H - .5) * z - .012 * g
    # the whole section breathes
    qx = take(low, x * .23 + .013 * t, y * .23 + .31); qy = take(low, x * .23 + .57, y * .23 - .011 * t); x = x + .010 * qx; y = y + .010 * qy
    a, b, c, d = take(low, x * .42, y * .42), take(mid, x * .55, y * .55), take(fine, x * .62, y * .62), take(dust, x * .66, y * .66)
    # cytoplasm: a crowd of dark grains, lighter in some places
    L = .37 + .055 * a + .060 * b + .100 * c + .075 * d - .13 * st(.55, 1.5, c + .5 * b)
    # folded membranes: thin pale lines that run side by side
    v = take(big, x * .50 + .2, y * .50 + .1) * 2.6 + .30 * take(low, x * .9, y * .9); w = np.abs(np.mod(v * 2.3, 1) - .5) * 2; where = st(-.1, .5, take(low, x * .36 + .4, y * .36 + .7)); near = st(.90, 1, w); L = L * (1 - .30 * where * st(.70, .9, w)) + .34 * where * near
    # large bodies with a fine even grain and a pale rim
    for i, o in enumerate(ORG):
        s = egg(x, y, o, take(low, x * .55 + .17 * i, y * .55) + .3 * b * .4, .055); m = st(.004, -.004, s); r2 = np.exp(-(s / .0050) ** 2); r3 = np.exp(-((s + .013) / .0042) ** 2); r4 = np.exp(-((s - .012) / .007) ** 2)
        inner = .47 + .120 * c + .085 * d + .045 * b + .05 * a
        if i in (2, 3, 5): cr = np.abs(np.mod((x * math.cos(o[4] + 1.2) + y * math.sin(o[4] + 1.2)) * 17 + .55 * b + .8 * a, 1) - .5) * 2; inner = .30 + .09 * c + .07 * d + .30 * st(.74, .96, cr) * st(-.012, -.030, s)
        if i == 0: inner = inner - .17 * st(.3, 1.2, take(mid, x * .21, y * .21) + a * .5)
        L = L * (1 - m) + inner * m; L = L * (1 - .55 * r4) + .10 * r4; L = np.maximum(L, (.70 + .09 * c) * r2); L = np.maximum(L, .55 * r3)
    # pockets, nearly black, each with a pale border
    for i, o in enumerate(VOID):
        s = egg(x, y, o, take(low, x * .75 + .23 * i, y * .75 + .02 * t) + .45 * take(mid, x * .22, y * .22 + .1 * i), .115); m = st(.005, -.005, s); deep = .045 + .020 * c + .020 * d + .10 * st(.9, 2.0, take(mid, x * .5 + .3, y * .5)); L = L * (1 - m) + deep * m; L = np.maximum(L, (.66 + .13 * c) * np.exp(-(s / .0046) ** 2)); L = L * (1 - .45 * np.exp(-((s - .014) / .007) ** 2))
    col = L[..., None] * np.array((1.0, .975, .855), F)
    # the bacteria, the only thing with a colour
    p, an = PATH[f]
    for i in range(M):
        X, Y = p[i]; r, el, k = P[i, 2], P[i, 3], an[i]; pulse = 1 + .018 * math.sin(t * 2.1 + P[i, 6]); split = st(.10, .92, np.float64(g)) if i in DIV else 0.; reach = r * (el + 1.2 * split) + .034
        u0, u1 = int(((X - reach - .02 * g) / z + W / H / 2) * H) - 8, int(((X + reach - .02 * g) / z + W / H / 2) * H) + 8; v0, v1 = int(((Y - reach + .012 * g) / z + .5) * H) - 8, int(((Y + reach + .012 * g) / z + .5) * H) + 8; u0, v0 = max(u0, 0), max(v0, 0)
        if u1 <= 0 or v1 <= 0 or u0 >= W or v0 >= H: continue
        S = (slice(v0, v1), slice(u0, u1)); dx, dy = x[S] - X, y[S] - Y; cs, sn = math.cos(k), math.sin(k); q1, q2 = dx * cs + dy * sn, -dx * sn + dy * cs
        half = r * (el - 1) * (1 - split) + r * 1.10 * split; wob = take(low, q1 * 1.3 + i * .37, q2 * 1.3 + i * .11) * .0026; n1 = np.clip(q1, -half, half); s = np.hypot(q1 - n1, q2) - r * pulse * .93 + wob
        if split:  # one body becomes two that still touch
            rr = r * pulse * .93; d1 = np.hypot(q1 - half, q2) - rr; d2 = np.hypot(q1 + half, q2) - rr; kk = r * (.95 - .62 * split); h = np.clip(.5 + .5 * (d2 - d1) / kk, 0, 1); two = d2 * (1 - h) + d1 * h - kk * h * (1 - h); mx = st(.05, .45, np.float64(split)); s = s * (1 - mx) + (two + wob) * mx
        tx, ty = q1 * .72 + i * .213, q2 * .72 + i * .391; n2, n3 = take(fine, tx, ty), take(dust, tx, ty); m = st(.0026, -.0026, s)
        body = .50 + .150 * n2 + .110 * n3 + .075 * take(mid, tx * 1.1, ty * 1.1) - .20 * st(-r * .25, -r * .85, s); body = body + .22 * np.exp(-((s + .0050) / .0034) ** 2); body = np.clip(body, .03, 1.2)[..., None]; red = body * np.array((1.38, .40, .45), F) + np.clip(body - .62, 0, 1) * np.array((.35, .75, .72), F)
        halo = np.exp(-((s - .0062) / .0042) ** 2)[..., None]; col[S] = col[S] * (1 - .75 * halo) + halo * .75 * np.array((.055, .045, .042), F); edge = np.exp(-((s - .0150) / .0032) ** 2)[..., None] * (.40 + .12 * n2[..., None]); col[S] = np.maximum(col[S], edge * np.array((1, .95, .86), F)); col[S] = col[S] * (1 - m[..., None]) + red * m[..., None]
    # the beam is uneven, the film has grain of its own
    vg = 1 - .42 * st(.42, 1.12, np.hypot((xx / W - .5) * 1.5, yy / H - .5)); gr = np.random.default_rng(900 + f).normal(0, .016, (H, W)).astype(F); col = np.clip(col * vg[..., None] * 1.12 + gr[..., None] * (.3 + L[..., None]), 0, 1); col = np.clip((col - .035) * 1.10, 0, 1) ** 1.12
    Image.fromarray((col * 255).astype(np.uint8)).save(f"{OUT}/{f:04}.png", compress_level=1)
os.makedirs(OUT, exist_ok=True); t0 = time.time(); n = 0
for f in range(A, B + 1, ST):
    if not os.path.exists(f"{OUT}/{f:04}.png"): frame(f); n += 1
print("TIME", n, "frames", round(time.time() - t0, 1), "s")
