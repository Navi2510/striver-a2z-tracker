from dryhelp import step
A = [2, 2, 3, 3, 3, 3, 4]; x = 3; n = 7
def run(first):
    lo, hi, ans = 0, n - 1, -1; s = []; tag = "FIRST" if first else "LAST"
    while lo <= hi:
        m = lo + (hi - lo) // 2; dim = [i for i in range(n) if i < lo or i > hi]
        if A[m] == x:
            s.append(step(A, ptr={"L": lo, "M": m, "H": hi}, ok=[m], dim=dim, vars={"ans": f"{ans} → {m}"}, changed=["ans"], check=f"arr[{m}] == 3 ✅ → go {'left' if first else 'right'}", en="Store and continue.", hi="Store karke aage.", title=f"{tag} mid = {m}")); ans = m
            if first: hi = m - 1
            else: lo = m + 1
        elif A[m] < x:
            s.append(step(A, ptr={"L": lo, "M": m, "H": hi}, hl=[m], dim=dim, vars={"ans": ans}, check=f"arr[{m}] = {A[m]} < 3 → right", en="Go right.", hi="Right.", title=f"{tag} mid = {m}")); lo = m + 1
        else:
            s.append(step(A, ptr={"L": lo, "M": m, "H": hi}, hl=[m], dim=dim, vars={"ans": ans}, check=f"arr[{m}] = {A[m]} > 3 → left", en="Go left.", hi="Left.", title=f"{tag} mid = {m}")); hi = m - 1
    return s, ans
f, fa = run(True); l, la = run(False)
o = f + l + [step(A, ok=list(range(fa, la + 1)), vars={"first": fa, "last": la, "count": f"{la} - {fa} + 1 = {la - fa + 1}"}, final=True, en="Block size.", hi="Block ka size.")]
b = []; c = 0
for i, v in enumerate(A):
    if v == x: c += 1
    b.append(step(A, ptr={"i": i}, ok=[i] if v == x else None, vars={"cnt": c}, changed=["cnt"] if v == x else None, check=f"arr[{i}] = {v}", en="Count if equal.", hi="Barabar ho to gino.", title=f"i = {i}"))
b.append(step(A, vars={"answer": c}, final=True, en="4 copies.", hi="4 copies."))
I = "arr = [2, 2, 3, 3, 3, 3, 4], x = 3"
DRY = {"brute": {"input": I, "steps": b}, "optimal": {"input": I, "steps": o}}
