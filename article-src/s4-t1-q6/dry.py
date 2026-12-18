from dryhelp import step
A = [5, 7, 7, 8, 8, 8, 10]; t = 8; n = 7
def run(first):
    lo, hi, ans = 0, n - 1, -1; s = []; tag = "FIRST" if first else "LAST"
    while lo <= hi:
        m = lo + (hi - lo) // 2; dim = [i for i in range(n) if i < lo or i > hi]
        if A[m] == t:
            mv = ("high", f"{hi} → {m-1}") if first else ("low", f"{lo} → {m+1}")
            s.append(step(A, name="nums", ptr={"L": lo, "M": m, "H": hi}, ok=[m], dim=dim, vars={"ans": f"{ans} → {m}", mv[0]: mv[1]}, changed=["ans", mv[0]], check=f"nums[{m}] = 8 == 8 ✅", en=("Store, keep looking LEFT." if first else "Store, keep looking RIGHT."), hi=("Store, LEFT me dhoondte raho." if first else "Store, RIGHT me dhoondte raho."), title=f"{tag} mid = {m}"))
            ans = m
            if first: hi = m - 1
            else: lo = m + 1
        elif A[m] < t:
            s.append(step(A, name="nums", ptr={"L": lo, "M": m, "H": hi}, hl=[m], dim=dim, vars={"ans": ans, "low": f"{lo} → {m+1}"}, changed=["low"], check=f"nums[{m}] = {A[m]} < 8", en="Go right.", hi="Right jao.", title=f"{tag} mid = {m}")); lo = m + 1
        else:
            s.append(step(A, name="nums", ptr={"L": lo, "M": m, "H": hi}, hl=[m], dim=dim, vars={"ans": ans, "high": f"{hi} → {m-1}"}, changed=["high"], check=f"nums[{m}] = {A[m]} > 8", en="Go left.", hi="Left jao.", title=f"{tag} mid = {m}")); hi = m - 1
    return s, ans
f, fa = run(True); l, la = run(False)
b = []; first = last = -1
for i, v in enumerate(A):
    if v == t:
        if first == -1: first = i
        last = i
    b.append(step(A, name="nums", ptr={"i": i}, ok=[i] if v == t else None, vars={"first": first, "last": last}, check=f"nums[{i}] = {v}" + (" == 8 ✅" if v == t else ""), en="Scan.", hi="Scan.", title=f"i = {i}"))
b.append(step(A, name="nums", ok=[3, 4, 5], vars={"answer": f"[{first}, {last}]"}, final=True, en="Done.", hi="Ho gaya."))
o = f + l + [step(A, name="nums", ok=[fa, la], vars={"answer": f"[{fa}, {la}]"}, final=True, en="First 3, last 5.", hi="First 3, last 5.")]
I = "nums = [5, 7, 7, 8, 8, 8, 10], target = 8"
DRY = {"brute": {"input": I, "steps": b}, "optimal": {"input": I, "steps": o}}
