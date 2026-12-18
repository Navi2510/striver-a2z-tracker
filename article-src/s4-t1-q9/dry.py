from dryhelp import step
def rot_sim(A, t, dup=False, ret_bool=False):
    lo, hi = 0, len(A) - 1; s = []; n = len(A)
    while lo <= hi:
        m = lo + (hi - lo) // 2; dim = [i for i in range(n) if i < lo or i > hi]; P = {"L": lo, "M": m, "H": hi}
        if A[m] == t:
            s.append(step(A, name="nums", ptr=P, ok=[m], dim=dim, check=f"nums[{m}] = {A[m]} == {t} ✅", en="Found.", hi="Mil gaya.", title=f"mid = {m}")); return s, (True if ret_bool else m)
        if dup and A[lo] == A[m] == A[hi]:
            s.append(step(A, name="nums", ptr=P, hl=[lo, m, hi], dim=dim, vars={"low": f"{lo} → {lo+1}", "high": f"{hi} → {hi-1}"}, changed=["low", "high"], check=f"nums[low] = nums[mid] = nums[high] = {A[m]}", en="Cannot tell which half is sorted: shrink both ends.", hi="Pata nahi kaunsa half sorted: dono end shrink.", title=f"mid = {m}")); lo += 1; hi -= 1; continue
        if A[lo] <= A[m]:
            inside = A[lo] <= t < A[m]
            s.append(step(A, name="nums", ptr=P, hl=list(range(lo, m + 1)), dim=dim, vars=({"high": f"{hi} → {m-1}"} if inside else {"low": f"{lo} → {m+1}"}), changed=["high" if inside else "low"], check=f"{A[lo]} <= {A[m]} → left sorted; {A[lo]} <= {t} < {A[m]}? " + ("yes → go left" if inside else "no → go right"), en="Left half sorted, range check.", hi="Left half sorted, range check.", title=f"mid = {m}"))
            if inside: hi = m - 1
            else: lo = m + 1
        else:
            inside = A[m] < t <= A[hi]
            s.append(step(A, name="nums", ptr=P, hl=list(range(m, hi + 1)), dim=dim, vars=({"low": f"{lo} → {m+1}"} if inside else {"high": f"{hi} → {m-1}"}), changed=["low" if inside else "high"], check=f"{A[lo]} > {A[m]} → right sorted; {A[m]} < {t} <= {A[hi]}? " + ("yes → go right" if inside else "no → go left"), en="Right half sorted, range check.", hi="Right half sorted, range check.", title=f"mid = {m}"))
            if inside: lo = m + 1
            else: hi = m - 1
    s.append(step(A, name="nums", dim=list(range(n)), check=f"low {lo} > high {hi}", en="Not found.", hi="Nahi mila.", final=True)); return s, (False if ret_bool else -1)
def lin(A, t, ret):
    s = []
    for i, v in enumerate(A):
        hit = v == t
        s.append(step(A, name="nums", ptr={"i": i}, ok=[i] if hit else None, hl=None if hit else [i], check=f"nums[{i}] = {v}" + (" == target ✅" if hit else ""), en="Check each.", hi="Har ek check.", title=f"i = {i}"))
        if hit: break
    s.append(step(A, name="nums", vars={"answer": ret}, final=True, en="Done.", hi="Ho gaya.")); return s
A = [3, 1, 2, 3, 3, 3, 3]
o, r = rot_sim(A, 2, dup=True, ret_bool=True); o.append(step(A, name="nums", ok=[2], vars={"answer": "true"}, final=True, en="Found.", hi="Mil gaya."))
I = "nums = [3, 1, 2, 3, 3, 3, 3], target = 2"
DRY = {"brute": {"input": I, "steps": lin(A, 2, "true")}, "optimal": {"input": I, "steps": o}}
