from dryhelp import step
A = [1, 2, 2, 3, 3, 5]; x = 3; n = len(A)
lo, hi, ans = 0, n - 1, n; o = []
while lo <= hi:
    m = lo + (hi - lo) // 2
    dim = [i for i in range(n) if i < lo or i > hi]
    good = A[m] > x if False else A[m] >= x
    sym = ">" if False else ">="
    if good:
        o.append(step(A, name="arr", ptr={"L": lo, "M": m, "H": hi}, ok=[m], dim=dim, vars={"ans": f"{ans} → {m}", "high": f"{hi} → {m-1}"}, changed=["ans", "high"], check=f"arr[{m}] = {A[m]} {sym} {x} ✅", en="Valid: store it, look left for a smaller index.", hi="Valid: store karo, left me chhota index dhoondo.", title=f"low={lo}, high={hi}, mid={m}"))
        ans = m; hi = m - 1
    else:
        o.append(step(A, name="arr", ptr={"L": lo, "M": m, "H": hi}, hl=[m], dim=dim, vars={"ans": ans, "low": f"{lo} → {m+1}"}, changed=["low"], check=f"arr[{m}] = {A[m]} {sym} {x} ❌", en="Too small: go right.", hi="Chhota: right jao.", title=f"low={lo}, high={hi}, mid={m}"))
        lo = m + 1
o.append(step(A, name="arr", ok=[ans] if ans < n else None, vars={"answer": ans}, final=True, en=f"low > high, loop ends. Answer = {ans}.", hi=f"low > high, loop khatam. Answer = {ans}."))
b = []
for i in range(n):
    good = A[i] > x if False else A[i] >= x
    b.append(step(A, name="arr", ptr={"i": i}, ok=[i] if good else None, hl=None if good else [i], check=f"arr[{i}] = {A[i]} → " + ("first match ✅ return " + str(i) if good else "no"), en="Linear scan from the left.", hi="Left se linear scan.", title=f"i = {i}"))
    if good: break
else:
    i = n
b.append(step(A, name="arr", ok=[i] if i < n else None, vars={"answer": i}, final=True, en=f"Answer = {i}.", hi=f"Answer = {i}."))
DRY = {"brute": {"input": "arr = [1, 2, 2, 3, 3, 5], x = 3", "steps": b}, "optimal": {"input": "arr = [1, 2, 2, 3, 3, 5], x = 3", "steps": o}}
