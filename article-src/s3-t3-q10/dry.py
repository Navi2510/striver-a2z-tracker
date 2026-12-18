from dryhelp import step, arr
A = [5, 3, 2, 4, 1]
b = [step(A, ptr={"i": 0}, hl=[0, 1, 2, 3, 4], vars={"pairs": 4}, check="5 > 3, 2, 4, 1", en="5 makes 4 inversions.", hi="5 se 4 inversions.", title="i = 0"),
     step(A, ptr={"i": 1}, hl=[1, 2, 4], vars={"pairs": 2}, check="3 > 2, 1", en="+2.", hi="+2.", title="i = 1"),
     step(A, ptr={"i": 2}, hl=[2, 4], vars={"pairs": 1}, check="2 > 1", en="+1.", hi="+1.", title="i = 2"),
     step(A, ptr={"i": 3}, hl=[3, 4], vars={"pairs": 1}, check="4 > 1", en="+1.", hi="+1.", title="i = 3"),
     step(A, vars={"answer": 8}, final=True, en="4 + 2 + 1 + 1 = 8.", hi="4 + 2 + 1 + 1 = 8.")]
o = []; a = A[:]; tot = 0
def ms(lo, hi):
    global tot
    if lo >= hi: return
    mid = (lo + hi) // 2; ms(lo, mid); ms(mid + 1, hi)
    L, R = a[lo:mid+1], a[mid+1:hi+1]; i = j = 0; c = 0
    while i < len(L) and j < len(R):
        if L[i] <= R[j]: i += 1
        else: c += len(L) - i; j += 1
    tot += c
    a[lo:hi+1] = sorted(a[lo:hi+1])
    o.append(step(arrays=[arr(L, "left"), arr(R, "right"), arr(a, "arr", ok=list(range(lo, hi+1)))], vars={"this merge": c, "total": tot}, changed=["total"] if c else None, check=f"merge {L} + {R}: +{c}", en=f"{c} inversion(s) across these halves.", hi=f"In halves ke beech {c} inversion.", title=f"merge [{lo}..{hi}]"))
ms(0, 4)
o.append(step(a, vars={"answer": tot}, final=True, en="Total 8.", hi="Total 8."))
DRY = {"brute": {"input": "a = [5, 3, 2, 4, 1]", "steps": b}, "optimal": {"input": "a = [5, 3, 2, 4, 1]", "steps": o}}
