"""Real measurements behind the newsroom articles marked as measured. Writes experiments.json. Repeatable: fixed seed."""
import hashlib, json, math, random, statistics as st, sys, time
from pathlib import Path
D = Path(__file__).parent; REF = json.loads((D / "reference.json").read_text(encoding="utf-8")); R = random.Random(20270101); out = {}
M = {"EcoRI": "GAATTC", "BamHI": "GGATCC", "HindIII": "AAGCTT", "NotI": "GCGGCCGC", "XhoI": "CTCGAG", "XbaI": "TCTAGA", "PstI": "CTGCAG", "SacI": "GAGCTC", "NheI": "GCTAGC", "SalI": "GTCGAC", "KpnI": "GGTACC", "BglII": "AGATCT", "ApaI": "GGGCCC", "SmaI": "CCCGGG"}
C = str.maketrans("ACGT", "TGCA")


def count(s, m):
    n = i = 0
    while (i := s.find(m, i)) >= 0: n += 1; i += 1
    return n


def rotation():
    """Start each circular record at every possible base. Compare a search that treats it as a line with one that closes the circle."""
    for k in ("puc19", "pbr322", "phix174"):
        s = REF[k]["seq"]; n = len(s); true = {e: count(s + s[:len(m) - 1], m) for e, m in M.items()}; short = wrong = closed = 0; miss = {}
        for r in range(n):
            t = s[r:] + s[:r]; a = [e for e, m in M.items() if count(t, m) != true[e]]; wrong += bool(a); short += len(a)
            for e in a: miss[e] = miss.get(e, 0) + 1
            closed += any(count(t + t[:len(m) - 1], m) != true[e] for e, m in M.items())
        out.setdefault("rotation", {})[k] = dict(starts=n, line_wrong=wrong, share=round(100 * wrong / n, 2), circle_wrong=closed, sites=sum(true.values()), per_enzyme=miss)


def least(s):
    """Start of the smallest rotation (two-pointer method)."""
    n = len(s); i, j, k = 0, 1, 0; t = s + s
    while i < n and j < n and k < n:
        a, b = t[i + k], t[j + k]
        if a == b: k += 1; continue
        if a > b: i += k + 1
        else: j += k + 1
        if i == j: j += 1
        k = 0
    return min(i, j)


def name(s):
    best = min((lambda x, i: x[i:] + x[:i])(x, least(x)) for x in (s, s.translate(C)[::-1])); return best, hashlib.sha256(best.encode()).hexdigest()


def fingerprint():
    N = 1500; seen = {}; same = 0; t0 = time.time()
    for q in range(N):
        s = "".join(R.choices("ACGT", k=R.randint(1000, 3000))); h = name(s)[1]; seen[h] = q; r = R.randrange(len(s)); t = s[r:] + s[:r]
        if R.random() < .5: t = t.translate(C)[::-1]
        same += name(t)[1] == h
    dt = time.time() - t0; chg = 0
    for q in range(300):
        s = "".join(R.choices("ACGT", k=2000)); i = R.randrange(2000); t = s[:i] + R.choice([c for c in "ACGT" if c != s[i]]) + s[i + 1:]; chg += name(s)[1] != name(t)[1]
    rec = {}
    for k in ("puc19", "pbr322", "phix174"):
        b, h = name(REF[k]["seq"]); s = REF[k]["seq"]; fw = b in s + s; pos = ((s + s).find(b) + 1) if fw else None; rec[k] = dict(first=b[:24], hash=h[:16], strand="given" if fw else "partner", start=pos)
    out["fingerprint"] = dict(molecules=N, recognised=same, distinct=len(seen), single_change_detected=chg, single_changes=300, ms_each=round(1000 * dt / (2 * N), 1), records=rec)


def place(y, gap, lo, hi):
    """Smallest total squared movement that keeps the order and the distance (pool adjacent violators)."""
    B = []
    for i, v in enumerate(y):
        B.append([v - i * gap, 1])
        while len(B) > 1 and B[-2][0] > B[-1][0]: v2, w2 = B.pop(); v1, w1 = B.pop(); B.append([(v1 * w1 + v2 * w2) / (w1 + w2), w1 + w2])
    z = [v for v, w in B for _ in range(w)]; top = hi - (len(y) - 1) * gap; return [min(max(v, lo), top) + i * gap for i, v in enumerate(z)]


def labels():
    """Two kinds of half circle with ten labels: spread evenly, or packed around one place that is chosen once per map."""
    N = 5000; H = 400; gap = 18; res = {}
    for kind in ("even", "crowded"):
        over0 = over1 = out_push = 0; mp, ms, wp, ws = [], [], [], []
        for _ in range(N):
            if kind == "even": a = [R.uniform(0, math.pi) for _ in range(10)]
            else: c = R.uniform(.5, math.pi - .5); a = [min(math.pi, max(0, R.gauss(c, .12))) for _ in range(10)]
            y = sorted(-300 * math.cos(t) for t in a); z = place(y, gap, -H, H); w = [y[0]]
            for v in y[1:]: w.append(max(v, w[-1] + gap))
            touch = lambda q: any(b - a < gap - 1e-6 for a, b in zip(q, q[1:])); over0 += touch(y); over1 += touch(z) or touch(w); out_push += w[-1] > H
            dp, ds = [abs(u - v) for u, v in zip(y, w)], [abs(u - v) for u, v in zip(y, z)]; mp.append(st.mean(dp)); ms.append(st.mean(ds)); wp.append(max(dp)); ws.append(max(ds))
        res[kind] = dict(maps=N, before=over0, after=over1, push_mean=round(st.mean(mp), 1), share_mean=round(st.mean(ms), 1), push_worst=round(st.mean(wp), 1), share_worst=round(st.mean(ws), 1), push_off_sheet=out_push)
    out["labels"] = dict(res, maps=2 * N, labels=10, gap=gap)


def crowd():
    for k in ("puc19", "pbr322", "phix174", "lambda"):
        s = REF[k]["sites"]; p = sorted(x for v in s.values() for x in v["starts"]); out.setdefault("crowd", {})[k] = dict(sites=len(p), cutters=sum(bool(v["starts"]) for v in s.values()), once=sum(len(v["starts"]) == 1 for v in s.values()), per_kb=round(1000 * len(p) / REF[k]["length"], 2), first=p[0], last=p[-1], length=REF[k]["length"])


def shared():
    """Longest stretch that pUC19 and pBR322 share around their common canonical beginning, with at most one differing letter."""
    a, b = (name(REF[k]["seq"])[0] for k in ("puc19", "pbr322")); n = 0; diff = []
    while True:
        if a[n] != b[n]:
            if diff: break
            diff.append(n)
        n += 1
    k = 0
    while a[-1 - k] == b[-1 - k]: k += 1
    where = {}
    for r, x in (("puc19", a), ("pbr322", b)):
        s = REF[r]["seq"]; L = len(s); comp = s.translate(C)[::-1]; st0 = (comp + comp).find(x); p = (st0 + diff[0]) % L; g = L - p; where[r] = dict(position=g, given=s[g - 1], partner=x[diff[0]])
    out["shared"] = dict(forward=n, backward=k, total=n + k, differences=len(diff), at=diff[0] + 1, where=where, puc19=a[diff[0] - 30:diff[0] + 30], pbr322=b[diff[0] - 30:diff[0] + 30])
    q = random.Random(7); y = sorted(-300 * math.cos(min(math.pi, max(0, q.gauss(1.25, .16)))) for _ in range(10)); out["labels"]["example"] = [[round(v, 1) for v in y], [round(v, 1) for v in place(y, 18, -400, 400)]]


for f in (rotation, fingerprint, labels, crowd, shared):
    t = time.time(); f(); print(f.__name__, round(time.time() - t, 1), "s")
(D / "experiments.json").write_text(json.dumps(out, indent=1), encoding="utf-8"); print(json.dumps(out, indent=None)[:3500])
