from dryhelp import step
S = list("   -042abc"); o = []; i = 0
o.append(step(S, name="s", dim=[0, 1, 2], ptr={"i": 3}, check="skip 3 spaces", en="Phase 1: leading spaces.", hi="Phase 1: leading spaces.", title="spaces"))
o.append(step(S, name="s", dim=[0, 1, 2], ok=[3], ptr={"i": 4}, vars={"sign": -1}, check="'-' → sign = -1", en="Phase 2: sign.", hi="Phase 2: sign.", title="sign"))
num = 0
for i in (4, 5, 6):
    num = num * 10 + int(S[i])
    o.append(step(S, name="s", dim=[0, 1, 2], ok=list(range(3, i + 1)), ptr={"i": i}, vars={"num": num}, changed=["num"], check=f"num = {num // 10}·10 + {S[i]} = {num}", en="Phase 3: digits.", hi="Phase 3: digits.", title=f"i = {i}"))
o.append(step(S, name="s", hl=[7], ptr={"i": 7}, vars={"num": num}, check="'a' is not a digit → stop", en="Phase 4: stop.", hi="Phase 4: ruko.", title="i = 7"))
o.append(step(S, name="s", vars={"answer": -42}, final=True, en="-1 · 42.", hi="-1 · 42."))
S2 = list("91283472332"); r = []; num = 0
for i, c in enumerate(S2):
    num = num * 10 + int(c)
    over = num >= 2**31 - 1
    r.append(step(S2, name="s", ok=list(range(i + 1)), ptr={"i": i}, vars={"call": f"helper({i})", "num": num}, changed=["num"], check=(f"{num} >= 2147483647 → return INT_MAX" if over else f"num = {num}"), en=("Overflow: clamp and return." if over else "Read one digit, recurse."), hi=("Overflow: clamp karke return." if over else "Ek digit padho, recurse."), title=f"helper({i})"))
    if over: break
r.append(step(S2, name="s", vars={"answer": 2147483647}, final=True, en="Clamped.", hi="Clamp."))
DRY = {"iterative": {"input": 's = "   -042abc"', "steps": o}, "recursive": {"input": 's = "91283472332"', "steps": r}}
