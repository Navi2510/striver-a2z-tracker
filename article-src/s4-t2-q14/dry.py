from dryhelp import step, arr
A = [2, 3, 6, 7, 9]; Bb = [1, 4, 8, 10]
small, big = (A, Bb) if len(A) <= len(Bb) else (Bb, A)
n1, n2 = len(small), len(big); n = n1 + n2; left = 5
INF = float("inf")
o = []; lo, hi = max(0, left - n2), min(left, n1)
while lo <= hi:
    m1 = (lo + hi) // 2; m2 = left - m1
    l1 = small[m1 - 1] if m1 > 0 else -INF; l2 = big[m2 - 1] if m2 > 0 else -INF
    r1 = small[m1] if m1 < n1 else INF; r2 = big[m2] if m2 < n2 else INF
    f = lambda v: "−∞" if v == -INF else ("+∞" if v == INF else v)
    valid = l1 <= r2 and l2 <= r1
    o.append(step(arrays=[arr(small, "small", ok=list(range(m1)), dim=list(range(m1, n1)), ptr={"cut": m1} if m1 < n1 else None), arr(big, "big", ok=list(range(m2)), dim=list(range(m2, n2)), ptr={"cut": m2} if m2 < n2 else None)],
        vars={"mid1": m1, "mid2": m2, "l1": f(l1), "r1": f(r1), "l2": f(l2), "r2": f(r2)},
        check=(f"l1 {f(l1)} <= r2 {f(r2)} and l2 {f(l2)} <= r1 {f(r1)} ✅ valid" if valid else (f"l1 {f(l1)} > r2 {f(r2)} → take fewer from small" if l1 > r2 else f"l2 {f(l2)} > r1 {f(r1)} → take more from small")),
        en="Green = left half. Check the cross borders.", hi="Green = left half. Cross kinare check.", title=f"low={lo}, high={hi}, mid1={m1}"))
    if valid:
        res = max(l1, l2)
        break
    if l1 > r2: hi = m1 - 1
    else: lo = m1 + 1
o.append(step(arrays=[arr(small, "small"), arr(big, "big")], vars={"answer": res}, final=True, en="Answer = max(l1, l2).", hi="Answer = max(l1, l2)."))
M = sorted(A + Bb)
b = []; i = j = 0; mg = []
while i < len(A) and j < len(Bb):
    if A[i] <= Bb[j]: mg.append(A[i]); i += 1
    else: mg.append(Bb[j]); j += 1
    b.append(step(arrays=[arr(A, "a", ptr={"i": i} if i < len(A) else None, dim=list(range(i))), arr(Bb, "b", ptr={"j": j} if j < len(Bb) else None, dim=list(range(j))), arr(mg, "merged", hl=[len(mg) - 1])], en="Append the smaller front.", hi="Chhota front append.", title=f"step {len(mg)}"))
mg += A[i:] + Bb[j:]
b.append(step(arrays=[arr(mg, "merged", ok=[4])], vars={"answer": mg[4]}, final=True, en="merged[4] = 6.", hi="merged[4] = 6."))
bt = [step(arrays=[arr(mg, "merge order", ok=[4], dim=list(range(5, len(mg))))], vars={"cnt": 5, "v": 6}, check="cnt == k = 5 → return 6", en="Stop at the 5th value.", hi="5th value pe ruko."),
      step(arrays=[arr(mg[:5], "visited")], vars={"answer": 6}, final=True, en="Done.", hi="Ho gaya.")]
I = "a = [2, 3, 6, 7, 9], b = [1, 4, 8, 10], k = 5"
DRY = {"brute": {"input": I, "steps": b}, "better": {"input": I, "steps": bt}, "optimal": {"input": I, "steps": o}}
