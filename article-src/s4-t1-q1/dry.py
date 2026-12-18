from dryhelp import step, rec, arr
A = [-1, 0, 3, 5, 9, 12]
def sim(t):
    lo, hi = 0, len(A) - 1; s = []
    while lo <= hi:
        m = lo + (hi - lo) // 2
        dim = [i for i in range(len(A)) if i < lo or i > hi]
        if A[m] == t:
            s.append(step(A, name="nums", ptr={"L": lo, "M": m, "H": hi}, ok=[m], dim=dim, vars={"low": lo, "mid": m, "high": hi}, check=f"nums[{m}] = {A[m]} == {t} ✅", en=f"Found at index {m}.", hi=f"Index {m} pe mil gaya.", title=f"mid = {lo} + ({hi} - {lo}) / 2 = {m}")); return s, m
        if A[m] < t:
            s.append(step(A, name="nums", ptr={"L": lo, "M": m, "H": hi}, hl=[m], dim=dim, vars={"low": f"{lo} → {m+1}", "high": hi}, changed=["low"], check=f"nums[{m}] = {A[m]} < {t} → go right", en="Target is bigger: drop mid and everything left of it.", hi="Target bada: mid aur uske left ka sab hatao.", title=f"mid = {lo} + ({hi} - {lo}) / 2 = {m}")); lo = m + 1
        else:
            s.append(step(A, name="nums", ptr={"L": lo, "M": m, "H": hi}, hl=[m], dim=dim, vars={"low": lo, "high": f"{hi} → {m-1}"}, changed=["high"], check=f"nums[{m}] = {A[m]} > {t} → go left", en="Target is smaller: drop mid and everything right of it.", hi="Target chhota: mid aur uske right ka sab hatao.", title=f"mid = {lo} + ({hi} - {lo}) / 2 = {m}")); hi = m - 1
    s.append(step(A, name="nums", dim=list(range(len(A))), vars={"low": lo, "high": hi}, check=f"low {lo} > high {hi} → space empty", en="Return -1.", hi="-1 return.", final=True)); return s, -1
it, _ = sim(9)
it.append(step(A, name="nums", ok=[4], vars={"answer": 4}, final=True, en="Answer 4 in 2 comparisons.", hi="2 comparisons me answer 4."))
r = [rec(["bs(0,5)"], extra=[arr(A, "nums", ptr={"L": 0, "M": 2, "H": 5}, hl=[2])], check="mid 2: 3 < 9 → call bs(3,5)", en="Recurse on the right half.", hi="Right half pe recurse.", title="call 1"),
     rec(["bs(0,5)", "bs(3,5)"], extra=[arr(A, "nums", ptr={"L": 3, "M": 4, "H": 5}, ok=[4], dim=[0, 1, 2])], check="mid 4: 9 == 9 ✅ return 4", en="Base hit: found.", hi="Mil gaya.", title="call 2"),
     rec(["bs(0,5)"], extra=[arr(A, "nums", ok=[4])], vars={"returned": 4}, en="4 travels back up to the first call.", hi="4 pehli call tak wapas aata hai.", final=True)]
miss, _ = sim(2)
DRY = {"iterative": {"input": "nums = [-1, 0, 3, 5, 9, 12], target = 9", "steps": it}, "recursive": {"input": "nums = [-1, 0, 3, 5, 9, 12], target = 9", "steps": r}}
