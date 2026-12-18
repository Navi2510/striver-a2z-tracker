from dryhelp import step
def msim(A, want_index=False):
    lo, hi, ans, idx = 0, len(A) - 1, float("inf"), -1; s = []; n = len(A)
    def V(): return {"ans": ans if ans != float("inf") else "∞", **({"index": idx} if want_index else {})}
    while lo <= hi:
        m = lo + (hi - lo) // 2; dim = [i for i in range(n) if i < lo or i > hi]; P = {"L": lo, "M": m, "H": hi}
        if A[lo] <= A[hi]:
            if A[lo] < ans: ans, idx = A[lo], lo
            s.append(step(A, ptr=P, ok=[lo], hl=list(range(lo, hi + 1)), dim=dim, vars=V(), changed=["ans"], check=f"{A[lo]} <= {A[hi]} → window sorted", en="Window sorted: its first value is its min. Stop.", hi="Window sorted: pehla value hi min. Stop.", title=f"low={lo}, high={hi}")); break
        if A[lo] <= A[m]:
            if A[lo] < ans: ans, idx = A[lo], lo
            s.append(step(A, ptr=P, hl=list(range(lo, m + 1)), dim=dim, vars=V(), changed=["ans"], check=f"{A[lo]} <= {A[m]} → left sorted, its min {A[lo]}", en="Record left min, go right.", hi="Left ka min record, right jao.", title=f"mid = {m}")); lo = m + 1
        else:
            if A[m] < ans: ans, idx = A[m], m
            s.append(step(A, ptr=P, hl=list(range(m, hi + 1)), dim=dim, vars=V(), changed=["ans"], check=f"{A[lo]} > {A[m]} → right sorted, its min {A[m]}", en="Record right min, go left.", hi="Right ka min record, left jao.", title=f"mid = {m}")); hi = m - 1
    return s, ans, idx
def scan(A, want_index=False):
    s = []; best = 0
    for i in range(len(A)):
        if A[i] < A[best]: best = i
        s.append(step(A, ptr={"i": i}, hl=[i], ok=[best], vars={"min": A[best], **({"index": best} if want_index else {})}, en="Track the minimum.", hi="Minimum track karo.", title=f"i = {i}"))
    return s, best
A = [4, 5, 6, 7, 0, 1, 2, 3]
o, a, ix = msim(A, True); o.append(step(A, ok=[ix], vars={"answer": ix}, final=True, en="Rotated 4 times.", hi="4 baar rotate."))
b, bi = scan(A, True); b.append(step(A, ok=[bi], vars={"answer": bi}, final=True, en="Done.", hi="Ho gaya."))
I = "arr = [4, 5, 6, 7, 0, 1, 2, 3]"
DRY = {"brute": {"input": I, "steps": b}, "optimal": {"input": I, "steps": o}}
