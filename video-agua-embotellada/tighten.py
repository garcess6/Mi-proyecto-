# CapCut-style pause removal, driven by the voice energy (Whisper stretches words over pauses).
# tighten(v, a, b) -> list of (start, end, gap_removed_before) source spans covering [a, b] with every
# silence longer than MAXGAP shrunk to about KEEP seconds.
import numpy as np
MAXGAP = 0.28   # pauses longer than this are cut
PRE, POST = 0.07, 0.09   # breathing room kept before the next word / after the last one

def tighten(v, a, b, maxgap=MAXGAP):
    i, j = int(a*100), min(int(b*100), len(v))
    out = []; cur = a; k = i; removed = 0.0
    while k < j:
        if v[k]: k += 1; continue
        s = k
        while k < j and not v[k]: k += 1
        if k >= j: break                      # trailing silence: caller's own padding decides
        if (k-s)/100 > maxgap and s > i:      # an inner pause
            cut_a, cut_b = s/100+POST, k/100-PRE
            out.append((round(cur,3), round(cut_a,3), round(removed,3)))
            removed = cut_b-cut_a; cur = cut_b
    out.append((round(cur,3), round(b,3), round(removed,3)))
    return [o for o in out if o[1]-o[0] > 0.04]

def mapper(spans, T0):
    """source time -> output time for a list of spans laid end to end from T0 (30 fps rounded)."""
    starts=[]; t=T0
    for s,e,_ in spans: starts.append(t); t += round((e-s)*30)/30
    def f(x):
        for (s,e,_),t0 in zip(spans,starts):
            if x < s: return t0          # inside a removed pause: snap to the next span
            if x <= e: return t0+(x-s)
        s,e,_=spans[-1]; return starts[-1]+(e-s)
    return f
