from dryhelp import step
A = [102, 4, 100, 1, 101, 3, 2, 1, 1]
b = [step(A, ptr={"x": 3}, hl=[3, 6, 5, 1], vars={"cnt": 4}, check="from 1: 2 ✓, 3 ✓, 4 ✓, 5 ✗", en="Each lookup scans the whole array.", hi="Har lookup poora array scan karta hai.", title="x = 1"),
     step(A, ptr={"x": 2}, hl=[2, 4, 0], vars={"cnt": 3}, check="from 100: 101 ✓, 102 ✓, 103 ✗", en="Shorter run.", hi="Chhota run.", title="x = 100"),
     step(A, ok=[3, 6, 5, 1], vars={"answer": 4}, final=True, en="Best over all starts = 4 (only 2 starts shown).", hi="Saare starts me best = 4 (sirf 2 starts dikhaye).")]
S = sorted(A); bt = []; last = None; cnt = 0; best = 0
for i, x in enumerate(S):
    if last is not None and x - 1 == last: cnt += 1; last = x; chk = f"{x} == {x-1}+1 → cnt {cnt}"; en, hi = "Extends the run.", "Run badha."
    elif x != last: cnt = 1; last = x; chk = f"new run at {x}"; en, hi = "Start a new run.", "Naya run."
    else: chk = f"{x} duplicate → skip"; en, hi = "Duplicate, ignore.", "Duplicate, ignore."
    best = max(best, cnt)
    bt.append(step(S, name="sorted", ptr={"i": i}, hl=[i], vars={"cnt": cnt, "best": best}, check=chk, en=en, hi=hi, title=f"x = {x}"))
bt.append(step(S, name="sorted", ok=[2, 3, 4, 5], vars={"answer": best}, final=True, en="Return 4.", hi="4 return."))
st = sorted(set(A)); o = []; best = 0
for x in st:
    if x - 1 in st:
        o.append(step(st, name="set", hl=[st.index(x)], check=f"{x-1} in set → not a start, skip", en="Not a start.", hi="Start nahi.", title=f"x = {x}")); continue
    c = 1
    while x + c in st: c += 1
    best = max(best, c)
    o.append(step(st, name="set", hl=[st.index(x)], ok=[st.index(x + k) for k in range(c)], vars={"cnt": c, "best": best}, changed=["best"], check=f"{x-1} not in set → start; count {c}", en=f"Run {x}..{x+c-1}.", hi=f"Run {x}..{x+c-1}.", title=f"x = {x}"))
o.append(step(st, name="set", ok=[0, 1, 2, 3], vars={"answer": best}, final=True, en="Return 4.", hi="4 return."))
I = "nums = [102, 4, 100, 1, 101, 3, 2, 1, 1]"
DRY = {"brute": {"input": I, "steps": b}, "better": {"input": I, "steps": bt}, "optimal": {"input": I, "steps": o}}
