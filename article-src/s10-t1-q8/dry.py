from dryhelp import step, arr
A = [6, 2, 3, 4, 7, 2, 1, 7, 1]; K = 4; n = 9
o = []; s = sum(A[:K]); best = s
o.append(step(arrays=[arr(A, "cards", ok=list(range(K)))], vars={"sum": s, "best": best}, check="all 4 from the front", en="Start.", hi="Start.", title="left 4"))
for i in range(1, K + 1):
    s -= A[K - i]; s += A[n - i]; best = max(best, s)
    o.append(step(arrays=[arr(A, "cards", ok=list(range(K - i)) + list(range(n - i, n)), dim=[K - i])], vars={"sum": s, "best": best}, changed=["best"] if s == best else None, check=f"− {A[K - i]} + {A[n - i]}", en="Move one card to the back side.", hi="Ek card back side pe.", title=f"left {K - i}"))
o.append(step(vars={"answer": best}, final=True, en="16 (6, 2 + 7, 1).", hi="16 (6, 2 + 7, 1)."))
DRY = {"brute": {"input": "[6,2,3,4,7,2,1,7,1], k = 4", "steps": o}, "optimal": {"input": "[6,2,3,4,7,2,1,7,1], k = 4", "steps": o}}
