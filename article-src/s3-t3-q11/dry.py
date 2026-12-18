from dryhelp import step, arr
A = [1, 3, 2, 3, 1]
b = [step(A, ptr={"i": 1, "j": 4}, hl=[1, 4], check="3 > 2·1 ✅", en="Pair (1, 4).", hi="Pair (1, 4).", title="(1, 4)"),
     step(A, ptr={"i": 3, "j": 4}, hl=[3, 4], check="3 > 2·1 ✅", en="Pair (3, 4).", hi="Pair (3, 4).", title="(3, 4)"),
     step(A, vars={"answer": 2}, final=True, en="All other pairs fail.", hi="Baaki pairs fail.")]
o = []; a = A[:]; tot = 0
def ms(lo, hi):
    global tot
    if lo >= hi: return
    mid = (lo + hi) // 2; ms(lo, mid); ms(mid + 1, hi)
    L, R = a[lo:mid+1], a[mid+1:hi+1]; r = 0; c = 0
    for x in L:
        while r < len(R) and x > 2 * R[r]: r += 1
        c += r
    tot += c
    a[lo:hi+1] = sorted(a[lo:hi+1])
    o.append(step(arrays=[arr(L, "left"), arr(R, "right"), arr(a, "arr", ok=list(range(lo, hi+1)))], vars={"pairs here": c, "total": tot}, changed=["total"] if c else None, check=f"count {L} vs 2×{R}: +{c}, then merge", en=f"{c} reverse pair(s) across these halves.", hi=f"In halves ke beech {c} reverse pair.", title=f"[{lo}..{hi}]"))
ms(0, 4)
o.append(step(a, vars={"answer": tot}, final=True, en="Total 2.", hi="Total 2."))
DRY = {"brute": {"input": "nums = [1, 3, 2, 3, 1]", "steps": b}, "optimal": {"input": "nums = [1, 3, 2, 3, 1]", "steps": o}}
