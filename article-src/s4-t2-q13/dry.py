from dryhelp import step, arr
A = [1, 3, 4, 7, 10, 12]; Bb = [2, 3, 6, 15]
small, big = (A, Bb) if len(A) <= len(Bb) else (Bb, A)
n1, n2 = len(small), len(big); n = n1 + n2; left = (n + 1) // 2
INF = float("inf")
o = []; lo, hi = 0, n1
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
        res = (max(l1, l2) + min(r1, r2)) / 2 if n % 2 == 0 else max(l1, l2)
        break
    if l1 > r2: hi = m1 - 1
    else: lo = m1 + 1
o.append(step(arrays=[arr(small, "small"), arr(big, "big")], vars={"answer": res}, final=True, en="Median from the borders.", hi="Kinaron se median."))
M = sorted(A + Bb)
b = []; i = j = 0; mg = []
while i < len(A) and j < len(Bb):
    if A[i] <= Bb[j]: mg.append(A[i]); i += 1
    else: mg.append(Bb[j]); j += 1
    b.append(step(arrays=[arr(A, "a", ptr={"i": i} if i < len(A) else None, dim=list(range(i))), arr(Bb, "b", ptr={"j": j} if j < len(Bb) else None, dim=list(range(j))), arr(mg, "merged", hl=[len(mg) - 1])], en="Append the smaller front.", hi="Chhota front append.", title=f"step {len(mg)}"))
mg += A[i:] + Bb[j:]
b.append(step(arrays=[arr(mg, "merged", ok=[4, 5])], vars={"answer": "(4 + 6) / 2 = 5.0"}, final=True, en="Middle two of 10.", hi="10 me beech ke do."))
bt = [step(arrays=[arr(mg, "merge order", ok=[4, 5], dim=list(range(6, 10)))], vars={"ind1": 4, "ind2": 5, "el1": 4, "el2": 6}, check="stop at cnt = 5", en="Same walk, but nothing stored except el1, el2.", hi="Wahi walk, bas el1, el2 store."),
      step(arrays=[arr(mg[:6], "visited")], vars={"answer": 5.0}, final=True, en="(4 + 6) / 2.", hi="(4 + 6) / 2.")]
I = "a = [1, 3, 4, 7, 10, 12], b = [2, 3, 6, 15]"
DRY = {"brute": {"input": I, "steps": b}, "better": {"input": I, "steps": bt}, "optimal": {"input": I, "steps": o}}
