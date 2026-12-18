from dryhelp import step
A = [10, 20, 30, 40, 50]; x = 25; n = 5
b = []; fl = ce = -1
for i, v in enumerate(A):
    if v <= x: fl = v
    if v >= x and ce == -1: ce = v
    b.append(step(A, ptr={"i": i}, hl=[i], vars={"floor": fl, "ceil": ce}, check=f"{v} <= 25? {'yes' if v <= x else 'no'}; {v} >= 25? {'yes' if v >= x else 'no'}", en="Update floor/ceil.", hi="floor/ceil update.", title=f"v = {v}"))
b.append(step(A, ok=[1, 2], vars={"answer": f"[{fl}, {ce}]"}, final=True, en="Done.", hi="Ho gaya."))
o = []; lo, hi, fl = 0, n - 1, -1
while lo <= hi:
    m = lo + (hi - lo) // 2; dim = [i for i in range(n) if i < lo or i > hi]
    if A[m] <= x:
        o.append(step(A, ptr={"L": lo, "M": m, "H": hi}, ok=[m], dim=dim, vars={"floor": f"{fl} → {A[m]}", "low": f"{lo} → {m+1}"}, changed=["floor", "low"], check=f"{A[m]} <= 25 ✅", en="Floor candidate; look right for bigger.", hi="Floor candidate; right me bada dhoondo.", title=f"FLOOR mid = {m}")); fl = A[m]; lo = m + 1
    else:
        o.append(step(A, ptr={"L": lo, "M": m, "H": hi}, hl=[m], dim=dim, vars={"floor": fl, "high": f"{hi} → {m-1}"}, changed=["high"], check=f"{A[m]} <= 25 ❌", en="Too big for floor: go left.", hi="Floor ke liye bada: left.", title=f"FLOOR mid = {m}")); hi = m - 1
lo, hi, ce = 0, n - 1, -1
while lo <= hi:
    m = lo + (hi - lo) // 2; dim = [i for i in range(n) if i < lo or i > hi]
    if A[m] >= x:
        o.append(step(A, ptr={"L": lo, "M": m, "H": hi}, ok=[m], dim=dim, vars={"ceil": f"{ce} → {A[m]}", "high": f"{hi} → {m-1}"}, changed=["ceil", "high"], check=f"{A[m]} >= 25 ✅", en="Ceil candidate; look left for smaller.", hi="Ceil candidate; left me chhota dhoondo.", title=f"CEIL mid = {m}")); ce = A[m]; hi = m - 1
    else:
        o.append(step(A, ptr={"L": lo, "M": m, "H": hi}, hl=[m], dim=dim, vars={"ceil": ce, "low": f"{lo} → {m+1}"}, changed=["low"], check=f"{A[m]} >= 25 ❌", en="Too small for ceil: go right.", hi="Ceil ke liye chhota: right.", title=f"CEIL mid = {m}")); lo = m + 1
o.append(step(A, ok=[1, 2], vars={"answer": f"[{fl}, {ce}]"}, final=True, en="Floor 20, ceil 30.", hi="Floor 20, ceil 30."))
I = "arr = [10, 20, 30, 40, 50], x = 25"
DRY = {"brute": {"input": I, "steps": b}, "optimal": {"input": I, "steps": o}}
