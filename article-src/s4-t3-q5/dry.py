from dryhelp import mstep
import bisect
M = [[1, 4, 9], [2, 5, 6], [3, 7, 8]]; n, m = 3, 3; req = 4
def cnt(x): return [bisect.bisect_right(r, x) for r in M]
o = []; lo, hi = 1, 9
while lo <= hi:
    md = lo + (hi - lo) // 2; c = cnt(md); s = sum(c); small = s <= req
    o.append(mstep(M, ok=[(i, j) for i in range(n) for j in range(c[i])], vars={"low": lo, "mid": md, "high": hi, "count": " + ".join(map(str, c)) + f" = {s}"}, check=f"count(≤ {md}) = {s} " + ("<= 4 → low = mid + 1" if small else "> 4 → high = mid - 1"), en="Green = values ≤ mid (upper bound per row).", hi="Green = ≤ mid values (har row upper bound).", title=f"x range [{lo}..{hi}], mid = {md}"))
    if small: lo = md + 1
    else: hi = md - 1
o.append(mstep(M, ok=[(1, 1)], vars={"answer": lo}, final=True, en="Median 5.", hi="Median 5."))
from dryhelp import step
flat = sorted(v for r in M for v in r)
b = [step(flat, name="sorted", ok=[4], vars={"index": "9 / 2 = 4"}, check="all[4] = 5", en="Flatten + sort, pick the middle.", hi="Flatten + sort, beech lo.", title="sort"), step(flat, name="sorted", ok=[4], vars={"answer": 5}, final=True, en="5.", hi="5.")]
I = "mat = [[1, 4, 9], [2, 5, 6], [3, 7, 8]]"
DRY = {"brute": {"input": I, "steps": b}, "optimal": {"input": I, "steps": o}}
