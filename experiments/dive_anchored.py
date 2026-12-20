"""Are more voices heard just before a whale dives? Implements dive-anchored-plan.md.

    python -I experiments/dive_anchored.py "$D/S19A/dswp-2014-2016-retagged-maor-2025.csv" "$D/S06"

Needs NumPy and SciPy. Tags, voices and the usable record follow voice_quorum.py (#128).
"""
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import ipi_roles as ir  # noqa: E402
import partner_fluke as pf  # noqa: E402
from voice_quorum import TAGS, voices  # noqa: E402

FS = 10


def tag_dives(tag, rows, sig, s06):
    date = next(r["date"] for r in rows if r["tag"] == tag)
    T = pf.Tag(Path(s06) / f"sw{date[2:4]}_{tag[2:]}prh10.mat")
    u = T.usable
    if np.mean(T.p[u] < -5) > 0.01:
        return None, date, "corrupt pressure"
    F = sig.get(tag)
    oth = [(r["t"], r["ipi"]) for r in rows if r["tag"] == tag and not r["focal"] and r["ipi"] is not None
           and (F is None or abs(r["ipi"] - F) > 0.10)]
    ot = np.array([t for t, _ in oth]); oi = np.array([i for _, i in oth])
    own = np.array([r["t"] for r in rows if r["tag"] == tag and r["focal"]])
    shallow = (T.p <= 10) & u
    n = len(T.p)
    intervals = []
    i = 0
    while i < n:
        if not shallow[i]:
            i += 1
            continue
        j = i
        while j < n and shallow[j]:
            j += 1
        if j - i >= 600:
            intervals.append((i, j))
        i = j

    def count(a, b, ann=None):
        t0, t1 = a / FS, b / FS
        sel = (ot >= t0) & (ot < t1)
        return voices(oi[sel])

    dives = []
    for k, (a, b) in enumerate(intervals):
        L = (b - a) / FS
        end = min(b + 3000, n)
        deep = np.flatnonzero(T.p[b:end] >= 30)
        is_dive = len(deep) > 0 and u[a:b + deep[0] + 1].all()
        dives.append({"k": k, "a": a, "b": b, "L": L, "dive": is_dive})
    out = []
    for d in dives:
        if not d["dive"] or d["L"] < 180:
            continue
        a, b, L = d["a"], d["b"], d["L"]
        V = count(b - 1200, b)
        refs = []
        for o in dives:
            if o["k"] == d["k"] or o["L"] < L + 120:
                continue
            s = o["a"] + int(round((L - 120) * FS))
            refs.append(count(s, s + 1200))
        t0, t1 = (b - 1200) / FS, b / FS
        out.append({"tag": tag, "date": date, "L": L, "V": V, "refs": refs,
                    "own": int(((own >= t0) & (own < t1)).sum())})
    return out, date, len(intervals)


def score(ds, key, seed):
    rng = np.random.default_rng(seed)
    S = sum(f(d[key]) - np.mean([f(x) for x in d["refs"]]) for d in ds for f in [FUN[key]])
    null = np.zeros(10000)
    for d in ds:
        r = np.array([FUN[key](x) for x in d["refs"]], float)
        null += r[rng.integers(0, len(r), 10000)] - r.mean()
    return S, float(np.mean(null >= S - 1e-12)), float(np.mean(null <= S + 1e-12))


FUN = {"V": lambda v: v, "any": lambda v: float(v >= 1)}


def main(s22, s06):
    rows = ir.load(s22)
    links, _ = ir.link(rows)
    doubled = {v["line"] for _, a, b, _ in links if a["focal"] and b["focal"] for v in (a, b)}
    sig = {t: v[0] for t, v in ir.signatures([r for r in rows if r["line"] not in doubled]).items()}
    scored, abst = [], Counter()
    print("tag     date        intervals  dives(L>=3min)  scored")
    for tag in TAGS:
        ds, date, info = tag_dives(tag, rows, sig, s06)
        if ds is None:
            print(f"{tag}  {date}  excluded: {info}")
            continue
        ok = [d for d in ds if len(d["refs"]) >= 2]
        abst["references<2"] += len(ds) - len(ok)
        for d in ok:
            d["any"] = d["V"]
        scored += ok
        print(f"{tag}  {date}  {info:6d}     {len(ds):6d}        {len(ok):6d}")
    S, pu, pl = score(scored, "V", 0)
    E = sum(np.mean(d["refs"]) for d in scored)
    print(f"\nDistinct voices in the last 2 min: {len(scored)} dives, observed {sum(d['V'] for d in scored)} vs expected {E:.2f}, "
          f"S {S:+.2f}, upper p {pu:.4f}, lower p {pl:.4f}; abstained {dict(abst)}")
    by = defaultdict(list)
    for d in scored:
        by[d["date"]].append(d)
    up = down = elig = 0
    for dt in sorted(by):
        x = sum(d["V"] - np.mean(d["refs"]) for d in by[dt])
        if len(by[dt]) >= 3:
            elig += 1
            up += x > 0
            down += x < 0
        print(f"  {dt}: {len(by[dt])} dives, S {x:+.2f}")
    bt = Counter(d["tag"] for d in scored)
    if bt:
        top = bt.most_common(1)[0][0]
        s2, pu2, pl2 = score([d for d in scored if d["tag"] != top], "V", 1)
        print(f"  Without {top} ({bt[top]} dives): S {s2:+.2f}, upper p {pu2:.4f}, lower p {pl2:.4f}")
    Sa, pua, pla = score(scored, "any", 2)
    print(f"Any other voice (0/1): observed {sum(d['V'] >= 1 for d in scored)} of {len(scored)} vs expected "
          f"{sum(np.mean([r >= 1 for r in d['refs']]) for d in scored):.2f}, S {Sa:+.2f}, upper p {pua:.4f}, lower p {pla:.4f}")
    print(f"Wearer's own codas in the pre-dive windows: {sum(d['own'] for d in scored)} in {sum(d['own'] > 0 for d in scored)} of {len(scored)} dives")
    if len(scored) < 20:
        v = "INCONCLUSIVE (fewer than 20 dives)"
    elif pu < 0.05 and elig and up / elig >= 0.6:
        v = "SUPPORT for A (more voices before dives)"
    elif pl < 0.05 and elig and down / elig >= 0.6:
        v = "SUPPORT for C (quiet before diving)"
    elif pu >= 0.05 and pl >= 0.05:
        v = "B (no excess beyond surface time)"
    else:
        v = "INCONCLUSIVE"
    print(f"Dates with >=3 dives: {elig}; S > 0 on {up}, S < 0 on {down}")
    print(f"Verdict: {v}")


if __name__ == "__main__":
    main(*sys.argv[1:3])
