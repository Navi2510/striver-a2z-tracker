from dryhelp import step, arr
A = [2, 3, 4, 7, 11]; k = 5; n = 5
MS = [A[i] - (i + 1) for i in range(n)]
b = []; kk = k
for i, v in enumerate(A):
    if v <= kk:
        b.append(step(A, ptr={"i": i}, hl=[i], vars={"k": f"{kk} → {kk+1}"}, changed=["k"], check=f"{v} <= {kk} → present, shift", en="Shift the answer.", hi="Answer khiskao.", title=f"v = {v}")); kk += 1
    else:
        b.append(step(A, ptr={"i": i}, dim=[i], vars={"k": kk}, check=f"{v} > {kk} → stop", en="No more effect.", hi="Ab koi asar nahi.", title=f"v = {v}")); break
b.append(step(A, vars={"answer": kk}, final=True, en="9.", hi="9."))
o = []; lo, hi = 0, n - 1
while lo <= hi:
    m = lo + (hi - lo) // 2; dim = [i for i in range(n) if i < lo or i > hi]; less = MS[m] < k
    o.append(step(arrays=[arr(A, "arr", ptr={"L": lo, "M": m, "H": hi}, hl=[m], dim=dim), arr(MS, "missing", hl=[m], dim=dim)], vars=({"low": f"{lo} → {m+1}"} if less else {"high": f"{hi} → {m-1}"}), changed=["low" if less else "high"], check=f"missing({m}) = {A[m]} - {m+1} = {MS[m]} " + ("< 5 → go right" if less else ">= 5 → go left"), en="Compare missing count with k.", hi="Missing count ko k se compare.", title=f"mid = {m}"))
    if less: lo = m + 1
    else: hi = m - 1
o.append(step(arrays=[arr(A, "arr", ok=[hi] if hi >= 0 else None), arr(MS, "missing")], vars={"low": lo, "high": hi, "answer": f"low + k = {lo} + {k} = {lo + k}"}, final=True, en="Answer 9 (missing: 1, 5, 6, 8, 9).", hi="Answer 9 (missing: 1, 5, 6, 8, 9)."))
I = "arr = [2, 3, 4, 7, 11], k = 5"
DRY = {"brute": {"input": I, "steps": b}, "optimal": {"input": I, "steps": o}}
