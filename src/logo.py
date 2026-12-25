"""Draws the wordmark and the helix. python src/logo.py writes the SVG and PNG files into assets/img."""
import math
from pathlib import Path
H, W, T, GAP = 100, 158, 19, 30          # height, width of a letter, thickness of a stroke, space between letters
OUT_R, IN_R = 25, 7                       # corner radii, outside and inside of a bend


def bar(*P, cut=(0, 0)):
    """An outline around a line with right-angled bends. cut leans the two ends, in units."""
    h = T / 2; n = len(P); D = [(P[i + 1][0] - P[i][0], P[i + 1][1] - P[i][1]) for i in range(n - 1)]; D = [(x / math.hypot(x, y), y / math.hypot(x, y)) for x, y in D]; L, R = [], []
    for i, (x, y) in enumerate(P):
        a, b = D[max(i - 1, 0)], D[min(i, n - 2)]
        if i in (0, n - 1):
            s = cut[0] if i == 0 else cut[1]; d = D[0] if i == 0 else D[-1]; nx, ny = -d[1], d[0]
            L.append((x + nx * h + d[0] * s / 2, y + ny * h + d[1] * s / 2, 0)); R.append((x - nx * h - d[0] * s / 2, y - ny * h - d[1] * s / 2, 0)); continue
        turn = a[0] * b[1] - a[1] * b[0]; mx, my = -a[1] - b[1], a[0] + b[0]
        L.append((x + mx * h, y + my * h, IN_R if turn > 0 else OUT_R)); R.append((x - mx * h, y - my * h, OUT_R if turn > 0 else IN_R))
    return round_(L + R[::-1])


def round_(Q):
    s = ""
    for i, (x, y, r) in enumerate(Q):
        if not r: s += f"{'L' if s else 'M'}{x:.1f} {y:.1f}"; continue
        for j, (px, py, _) in enumerate((Q[i - 1], Q[(i + 1) % len(Q)])):
            k = r / math.hypot(px - x, py - y); a, b = x + (px - x) * k, y + (py - y) * k
            s += f"{'L' if s else 'M'}{a:.1f} {b:.1f}" if j == 0 else f"Q{x:.1f} {y:.1f} {a:.1f} {b:.1f}"
    return s + "Z"


def poly(*P): return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in P) + "Z"


def helix(w, t, turns=1.0, height=H, gap=4, rungs=True):
    """Two strands that pass over and under each other, with the lower one cut at the crossing."""
    a = (w - t * 1.25) / 2; c = w / 2; k = 2 * math.pi * turns / height; out = []
    def piece(sign, y0, y1, n=26):
        A, B = [], []
        for i in range(n + 1):
            y = y0 + (y1 - y0) * i / n; x = c - sign * a * math.cos(k * y); dx = sign * a * k * math.sin(k * y); q = math.hypot(dx, 1); nx = t / 2 * q
            A.append((x - nx, y)); B.append((x + nx, y))
        out.append(poly(*A, *B[::-1]))
    X = [height / turns * (i + .5) / 2 for i in range(int(2 * turns))]; g = gap + t * .55
    for s, sign in enumerate((1, -1)):
        y = 0
        for i, x in enumerate(X):
            if i % 2 == s: piece(sign, y, x - g); y = x + g
        piece(sign, y, height)
    if rungs:
        for i in range(int(turns * 2) + 1):
            y = min(max(height / turns * i / 2, t * .36), height - t * .36); i_ = t * .72 + 2.6
            if 0 < i < turns * 2: x0 = c - a + i_ + t * .1; out.append(poly((x0, y - t * .36), (w - x0, y - t * .36), (w - x0, y + t * .36), (x0, y + t * .36)))
    return out


t, m = T / 2, H / 2
GLYPH = {
    "S": (W, [bar((W, t), (t, t), (t, m), (W - t, m), (W - t, H - t), (6.5, H - t), cut=(-13, 13))]),
    "P": (W, [bar((0, t), (W - t, t), (W - t, 64), (T + 13, 64), cut=(0, 0)), poly((0, T + 13), (T, T + 13), (T, H), (0, H))]),
    "L": (W - 12, [bar((t, 0), (t, H - t), (W - 12, H - t), cut=(0, -13))]),
    "H": (W, [poly((0, 0), (T, 0), (T, H), (0, H)), poly((W - T, 0), (W, 0), (W, H), (W - T, H), (W - T, m + t), (T + 13, m + t), (T + 13, m - t), (W - T, m - t))]),
    "E": (W - 4, [bar((W - 4, t), (t, t), (t, H - t), (W - 4, H - t), cut=(-13, -13)), poly((T + 13, m - t), (W - 30, m - t), (W - 30 - 13, m + t), (T + 13, m + t))]),
    "N": (W, [poly((0, 0), (27, 0), (W, H), (W - 27, H)), poly((0, 21), (T, 21 + T * H / (W - 27)), (T, H), (0, H)), poly((W, H - 21), (W - T, H - 21 - T * H / (W - 27)), (W - T, 0), (W, 0))]),
    "T": (W + 4, [poly((0, 0), (W + 4, 0), (W + 4 - 13, T), (13, T)), poly((W / 2 + 2 - t, T + 13), (W / 2 + 2 + t, T + 13), (W / 2 + 2 + t, H), (W / 2 + 2 - t, H))]),
    "I": (60, helix(60, 11, gap=4)),
}


def svg(parts, w, h, fill="#fff"): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:g} {h:g}" width="{w:g}" height="{h:g}"><path fill="{fill}" d="{"".join(parts)}"/></svg>'


def shift(d, dx):
    import re
    n = [0]
    def f(q): n[0] += 1; return f"{float(q.group()) + dx:.1f}" if n[0] % 2 else q.group()
    return re.sub(r"-?\d+(?:\.\d+)?", f, d)


def word(text="SPILHENST", fill="#fff"):
    x = 0; out = []
    for ch in text:
        w, parts = GLYPH[ch]; out += [shift(p, x) for p in parts]; x += w + GAP
    return svg(out, x - GAP, H, fill)


def files():
    """The SVG files are the originals. The PNG files are for people who need a picture."""
    from playwright.sync_api import sync_playwright
    A = Path(__file__).parent / "assets/img"; mark = svg(helix(64, 11.5, 2, 200), 64, 200)
    (A / "logo.svg").write_text(word(), encoding="utf-8"); (A / "mark.svg").write_text(mark, encoding="utf-8")
    icon = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256"><rect width="256" height="256" rx="44" fill="#040505"/><path transform="translate(75 28)" fill="#fff" d="{"".join(helix(106, 25, 1, 200, 8))}"/></svg>'
    (A / "icon.svg").write_text(icon, encoding="utf-8")
    with sync_playwright() as p:
        b = p.chromium.launch(); g = b.new_page(viewport={"width": 1600, "height": 256}, device_scale_factor=1)
        for name, art, scale in (("logo.png", word(), 2), ("icon-256.png", icon, 1)):
            g = b.new_page(viewport={"width": 1600, "height": 256}, device_scale_factor=scale); g.set_content(f'<body style="margin:0;background:transparent">{art.replace("<svg ", "<svg style=display:block ")}'); g.locator("svg").screenshot(path=str(A / name), omit_background=True)
        b.close()


if __name__ == "__main__": files()
