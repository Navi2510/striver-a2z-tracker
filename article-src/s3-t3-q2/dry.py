from dryhelp import step
A = [1, 1, 1, 3, 3, 2, 2, 2]; n = 8
s = [step(A, hl=[0, 1, 2], vars={"count(1)": 3}, check="3 > 8/3 = 2 ✅", en="1 qualifies.", hi="1 qualify.", title="x = 1"),
     step(A, hl=[3, 4], vars={"count(3)": 2}, check="2 > 2 ❌", en="3 doesn't.", hi="3 nahi.", title="x = 3"),
     step(A, hl=[5, 6, 7], vars={"count(2)": 3}, check="3 > 2 ✅", en="2 qualifies → list has 2, stop.", hi="2 qualify → list me 2, ruko.", title="x = 2"),
     step(A, ok=[0, 1, 2, 5, 6, 7], vars={"answer": "[1, 2]"}, final=True, en="Return [1, 2].", hi="[1, 2] return.")]
h = []; f = {}; ls = []
for i, x in enumerate(A):
    f[x] = f.get(x, 0) + 1
    hit = f[x] == 3
    if hit: ls.append(x)
    h.append(step(A, ptr={"i": i}, hl=[i], vars={f"freq[{k}]": v for k, v in f.items()} | {"ls": str(ls)}, changed=["ls"] if hit else None, check=f"freq[{x}] = {f[x]}" + (" == mini 3 → add" if hit else ""), en=(f"{x} reached 3 → add." if hit else f"Count {x}."), hi=(f"{x} 3 pe pahuncha → add." if hit else f"{x} gino."), title=f"i = {i}"))
h.append(step(A, ok=[0, 1, 2, 5, 6, 7], vars={"answer": "[1, 2]"}, final=True, en="Return [1, 2].", hi="[1, 2] return."))
o = []; c1 = c2 = 0; e1 = e2 = None
for i, x in enumerate(A):
    if c1 == 0 and x != e2: e1, c1 = x, 1; chk = f"cnt1 == 0 → el1 = {x}"
    elif c2 == 0 and x != e1: e2, c2 = x, 1; chk = f"cnt2 == 0 → el2 = {x}"
    elif x == e1: c1 += 1; chk = f"{x} == el1 → cnt1++"
    elif x == e2: c2 += 1; chk = f"{x} == el2 → cnt2++"
    else: c1 -= 1; c2 -= 1; chk = f"{x} matches neither → both --"
    o.append(step(A, ptr={"i": i}, hl=[i], vars={"el1": e1, "cnt1": c1, "el2": e2, "cnt2": c2}, check=chk, en="Voting.", hi="Voting.", title=f"i = {i}"))
o.append(step(A, hl=[0, 1, 2, 5, 6, 7], vars={"count(1)": 3, "count(2)": 3, "mini": 3}, check="verify: 3 >= 3 ✅, 3 >= 3 ✅", en="Both candidates pass verification.", hi="Dono candidates verify pass.", title="verify"))
o.append(step(A, ok=[0, 1, 2, 5, 6, 7], vars={"answer": "[1, 2]"}, final=True, en="Return [1, 2].", hi="[1, 2] return."))
I = "nums = [1, 1, 1, 3, 3, 2, 2, 2]"
DRY = {"brute": {"input": I, "steps": s}, "better": {"input": I, "steps": h}, "optimal": {"input": I, "steps": o}}
