"""A circular plasmid map drawn from a real sequence.

Everything on the map is calculated here from the letters: the ticks, the GC track,
the arcs of the features and the row each label sits in. Nothing is placed by hand.
"""
import math

TAU = 2 * math.pi


def _esc(t):
    return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def _spread(want, gap, lo, hi):
    """Label rows: never closer together than gap, otherwise as near as possible to where they belong."""
    if not want: return []
    out = list(want)
    for i in range(1, len(out)):
        if out[i] < out[i - 1] + gap: out[i] = out[i - 1] + gap
    d = sum(want) / len(want) - sum(out) / len(out)
    out = [y + d for y in out]
    if out[0] < lo: out = [y + (lo - out[0]) for y in out]
    if out[-1] > hi: out = [y - (out[-1] - hi) for y in out]
    return out


def _gc(seq, a, b):
    n = len(seq); s = "".join(seq[i % n] for i in range(a, b))
    return 100 * (s.count("G") + s.count("C")) / max(1, len(s))


def _ctx(seq, start, length, flank):
    n = len(seq); a = start - 1 - flank
    return "".join(seq[i % n] for i in range(a, a + length + 2 * flank))


def _lanes(feats):
    lane = []
    for f in feats:
        a, b = f[1], f[2]
        for i, used in enumerate(lane):
            if all(not (a <= v and u <= b) for u, v in used): used.append((a, b)); f.append(i); break
        else: lane.append([(a, b)]); f.append(len(lane) - 1)
    return feats


def _pt(cx, cy, n, bp, rad):
    a = TAU * (bp % n) / n
    return (cx + rad * math.sin(a), cy - rad * math.cos(a))


def _arc(cx, cy, n, a, b, rad):
    (x1, y1), (x2, y2) = _pt(cx, cy, n, a, rad), _pt(cx, cy, n, b, rad)
    return f"M{x1:.1f} {y1:.1f}A{rad:.0f} {rad:.0f} 0 {int((b - a) % n > n / 2)} 1 {x2:.1f} {y2:.1f}"


def map_svg(r, feats, motifs, W, H, cx, cy, R, labels=True, fs=1.0, cls=""):
    """One drawing. feats: (name, start, end, strand, kind, note)."""
    seq = r["seq"]; n = r["length"]; o = []; d = .26
    P = lambda bp, rad: _pt(cx, cy, n, bp, rad)
    step = 100 if n < 4000 else (200 if n < 9000 else 1000)
    big = step * 5

    t = []
    for b in range(0, n, step):
        x1, y1 = P(b, R - 10); x2, y2 = P(b, R - (28 if b % big == 0 else 18))
        t.append(f"M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}")
        if b % big == 0:
            x, y = P(b, R - 42)
            o.append(f'<text class="num" x="{x:.0f}" y="{y + 5 * fs:.0f}" text-anchor="middle" font-size="{16 * fs:.0f}">{b or 1}</text>')
    o.insert(0, f'<path class="tick" d="{"".join(t)}"/>')

    # GC content in windows of 180 bases, the window the application uses
    win, st = 180, max(8, n // 170); base = R - 76; pts = []
    raw = [_gc(seq, b - win // 2, b + win // 2) for b in range(0, n, st)]
    vals = [(raw[i - 1] + raw[i] + raw[(i + 1) % len(raw)]) / 3 for i in range(len(raw))]
    mean = sum(vals) / len(vals)
    for i, v in enumerate(vals):
        x, y = P(i * st, base + max(-19, min(19, (v - mean) * 1.5)))
        pts.append(f"{x:.0f} {y:.0f}")
    o.append(f'<circle class="gc-base" cx="{cx}" cy="{cy}" r="{base:.0f}"/>')
    o.append(f'<path class="gc" pathLength="1" d="M{"L".join(pts)}Z"/>')

    o.append(f'<circle class="ring-in" cx="{cx}" cy="{cy}" r="{R - 10:.0f}"/>')
    o.append(f'<circle class="ring-out" pathLength="1" cx="{cx}" cy="{cy}" r="{R:.0f}"/>')

    out_lab = []
    for f in _lanes([list(x) for x in feats]):
        name, a, b, sd, kind, note, lane = f
        rad = R - 150 - lane * 40; span = (b - a) % n or n
        arcpx = span / n * TAU * rad
        head = min(span * .4, n * 19 / (TAU * rad)) if arcpx > 30 else 0
        mid = (a + span / 2) % n; gc = _gc(seq, a - 1, b)
        body = _arc(cx, cy, n, a + (head if sd < 0 else 0), b - (head if sd > 0 else 0), rad)
        g = [f'<path class="feat f-{kind}" pathLength="1" d="{body}"/>']
        if head:
            tip, tail = (b, b - head) if sd > 0 else (a, a + head)
            hx, hy = P(tip, rad); ax, ay = P(tail, rad + 14); bx, by = P(tail, rad - 14)
            g.append(f'<path class="head f-{kind}" d="M{ax:.1f} {ay:.1f}L{hx:.1f} {hy:.1f}L{bx:.1f} {by:.1f}Z"/>')
        g.append(f'<path class="hit" d="{_arc(cx, cy, n, a, b, rad)}"/>')
        if arcpx < 40:
            mx, my = P(mid, rad); g.append(f'<circle class="hit" cx="{mx:.1f}" cy="{my:.1f}" r="17"/>')
        inside = labels and span / n > .2
        if inside:
            lx, ly = P(mid, rad - 48)
            g.append(f'<text class="fname" x="{lx:.0f}" y="{ly + 6 * fs:.0f}" text-anchor="middle" font-size="{22 * fs:.0f}">{_esc(name)}</text>')
        data = {"k": "feature", "name": name, "pos": f"{a:,} to {b:,}", "len": f"{span + 1:,} bp",
                "strand": "forward strand" if sd > 0 else "reverse strand", "gc": f"{gc:.1f}% GC",
                "note": note, "ctx": _ctx(seq, a, min(span, 21), 9), "lit": str(min(span, 21)), "flank": "9"}
        if labels and not inside:
            out_lab.append(dict(bp=mid, rad=rad, name=name, sub=f"{a:,}", kind=kind, data=data, mark=""))
        att = "".join(f' data-{k}="{_esc(v)}"' for k, v in data.items())
        o.append(f'<g class="lab lab-{kind}" style="--s:{d:.3f}"{att if labels else ""}'
                 + (f' tabindex="0" role="button" aria-label="{_esc(name)}, {a} to {b}"' if labels and inside else "")
                 + f'>{"".join(g)}</g>')
        d += .03

    hits = sorted((p, e) for e, v in r["sites"].items() for p in v["starts"])
    for p, e in hits:
        m = motifs.get(e, ""); x1, y1 = P(p, R - 12); x2, y2 = P(p, R + 12)
        mark = f'<path class="site" d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}"/>'
        data = {"k": "site", "name": e, "pos": f"{p:,}", "len": f"{len(m)} bp",
                "strand": f"{len(r['sites'][e]['starts'])} site" if len(r["sites"][e]["starts"]) == 1 else f"{len(r['sites'][e]['starts'])} sites",
                "gc": m, "note": "", "ctx": _ctx(seq, p, len(m), 12), "lit": str(len(m)), "flank": "12"}
        if labels:
            out_lab.append(dict(bp=p, rad=R, name=e, sub=f"{p:,}", kind="site", data=data, mark=mark))
        else:
            o.append(f'<g class="lab lab-site">{mark}</g>')

    box = [cx - R - 18, cy - R - 18, cx + R + 18, cy + R + 18]
    if labels:
        out_lab.sort(key=lambda l: l["bp"] % n)
        N = len(out_lab)
        if N:
            want = [(l["bp"] % n) / n for l in out_lab]
            best = min(((sum(min((a - (k / 720 + i / N)) % 1, ((k / 720 + i / N) - a) % 1) for i, a in enumerate(want)), k / 720) for k in range(720)))[1]
            d = .46
            for i, l in enumerate(out_lab):
                orb = R + 15 + i * 5.6; txr = R + 108
                a0 = (l["bp"] % n) / n; a1 = (best + i / N) % 1
                delta = (a1 - a0 + .5) % 1 - .5
                sx, sy = _pt(cx, cy, 1, a0, l["rad"] + (12 if l["kind"] == "site" else 8))
                ox, oy = _pt(cx, cy, 1, a0, orb); ex, ey = _pt(cx, cy, 1, a1, orb)
                tx0, ty0 = _pt(cx, cy, 1, a1, txr - 14); tx, ty = _pt(cx, cy, 1, a1, txr)
                lead = (f'M{sx:.1f} {sy:.1f}L{ox:.1f} {oy:.1f}'
                        f'A{orb:.0f} {orb:.0f} 0 {int(abs(delta) > .5)} {int(delta > 0)} {ex:.1f} {ey:.1f}'
                        f'L{tx0:.1f} {ty0:.1f}')
                sn = math.sin(TAU * a1)
                an = "middle" if abs(sn) < .17 else ("start" if sn > 0 else "end")
                dy = (-14 if math.cos(TAU * a1) > 0 else 22) if an == "middle" else 6 * fs
                px = tx + (0 if an == "middle" else (8 if sn > 0 else -8))
                tw = len(l["name"] + " " + l["sub"]) * 11.2 * fs
                x0 = px if an == "start" else (px - tw if an == "end" else px - tw / 2)
                box[0] = min(box[0], x0 - 6); box[2] = max(box[2], x0 + tw + 6)
                box[1] = min(box[1], ty + dy - 22 * fs); box[3] = max(box[3], ty + dy + 12 * fs)
                o.append(f'<g class="lab lab-{l["kind"]}" style="--s:{d:.3f}" tabindex="0" role="button"'
                         + "".join(f' data-{k}="{_esc(v)}"' for k, v in l["data"].items())
                         + f' aria-label="{_esc(l["name"])} at {l["sub"]}">{l["mark"]}'
                         + f'<path class="lead" pathLength="1" d="{lead}"/><circle class="dot" cx="{sx:.1f}" cy="{sy:.1f}" r="3"/>'
                         + f'<text class="lname" x="{px:.0f}" y="{ty + dy:.0f}" text-anchor="{an}" font-size="{19 * fs:.0f}">{_esc(l["name"])}<tspan class="pos" dx="9">{l["sub"]}</tspan></text>'
                         + f'<circle class="hitbox" cx="{px + (0 if an == "middle" else (46 if sn > 0 else -46)):.0f}" cy="{ty + dy - 5:.0f}" r="{54 * fs:.0f}"/></g>')
                d += .028
    o.append(f'<g class="core" style="--s:0.40"><text x="{cx}" y="{cy - 2 * fs:.0f}" text-anchor="middle" class="cname" font-size="{46 * fs:.0f}">{_esc(r["name"])}</text>'
             f'<text x="{cx}" y="{cy + 32 * fs:.0f}" text-anchor="middle" class="cnum" font-size="{18 * fs:.0f}">{n:,} bp</text>'
             f'<text x="{cx}" y="{cy + 58 * fs:.0f}" text-anchor="middle" class="cnum dim" font-size="{15 * fs:.0f}">{r["gc"]}% GC, {len(hits)} sites</text></g>')
    if labels:
        o.append(f'<g class="probe" aria-hidden="true"><path class="probe-ray"/><circle class="probe-dot" r="3.5"/>'
                 f'<text class="probe-num" x="{cx}" y="{cy + 102:.0f}" text-anchor="middle" font-size="17"></text>'
                 f'<text class="probe-seq" x="{cx}" y="{cy + 128:.0f}" text-anchor="middle" font-size="16"></text></g>')
    vw, vh = (box[2] - box[0], box[3] - box[1]) if labels else (W, H)
    vb = (f'{box[0]:.0f} {box[1]:.0f} {vw:.0f} {vh:.0f}') if labels else f'0 0 {W} {H}'
    lab = f'Circular map of {r["name"]}: {n:,} base pairs, {len(feats)} features and {len(hits)} restriction sites, all calculated from the published sequence'
    return (f'<svg class="pmap-svg {cls}" viewBox="{vb}" width="{vw:.0f}" height="{vh:.0f}" role="img" aria-label="{_esc(lab)}" '
            f'data-cx="{cx}" data-cy="{cy}" data-r="{R}">{"".join(o)}</svg>')


def pmap(r, feats, motifs, cap="", seq=True, split=False):
    sites = sorted((p, e) for e, v in r["sites"].items() for p in v["starts"])
    wide = map_svg(r, feats, motifs, 1420, 1180, 710, 590, 384, True, 1.0, "wide")
    narrow = map_svg(r, feats, motifs, 760, 760, 380, 380, 290, False, 1.5, "narrow")
    btn = lambda n_, p, k, **kw: ('<li><button type="button" class="lab-' + k + '" data-k="' + k + '" data-name="' + _esc(n_) + '" data-pos="' + p + '"'
                                  + "".join(f' data-{a}="{_esc(b)}"' for a, b in kw.items()) + f'>{_esc(n_)}<span class="pos">{p}</span></button></li>')
    lst = "".join(btn(e, f"{p:,}", "site", len=f"{len(motifs.get(e, ''))} bp", strand=f"{len(r['sites'][e]['starts'])} site" if len(r["sites"][e]["starts"]) == 1 else f"{len(r['sites'][e]['starts'])} sites", gc=motifs.get(e, ""),
                     ctx=_ctx(r["seq"], p, len(motifs.get(e, "")), 12), lit=str(len(motifs.get(e, ""))), flank="12") for p, e in sites)
    lst += "".join(btn(f[0], f"{f[1]:,}", f[4], len=f"{((f[2] - f[1]) % r['length'] or r['length']) + 1:,} bp", strand="forward strand" if f[3] > 0 else "reverse strand",
                       gc=f"{_gc(r['seq'], f[1] - 1, f[2]):.1f}% GC", note=f[5], ctx=_ctx(r["seq"], f[1], min((f[2] - f[1]) % r["length"], 21), 9),
                       lit=str(min((f[2] - f[1]) % r["length"], 21)), flank="9") for f in feats)
    sq = f' data-seq="{r["seq"]}"' if seq else ""
    tag = "figure" if cap else "div"
    stage = f'<div class="pmap-stage">{wide}{narrow}<div class="pcard" hidden></div></div>'
    if split: stage = f'<div class="pmap-track"><div class="pmap-sticky">{stage}</div></div>'
    return (f'<{tag} class="pmap{" pmap-scroll" if split else ""}" data-n="{r["length"]}"{sq}>{stage}'
            f'<ul class="pmap-list">{lst}</ul>'
            + (f'<figcaption>{cap}</figcaption>' if cap else "") + f'</{tag}>')
