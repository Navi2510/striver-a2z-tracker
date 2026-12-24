from dryhelp import step, arr
A = [3, 2, 1, 0, 4]; m = 0; o = []
for i, x in enumerate(A):
    if i > m:
        o.append(step(arrays=[arr(A, "nums", hl=[i], ok=list(range(m + 1)))], vars={"i": i, "maxReach": m}, check=f"{i} > {m} → stuck", en="Can't reach i.", hi="i tak nahi pahunch sakte.", title=f"i = {i}")); break
    m = max(m, i + x)
    o.append(step(arrays=[arr(A, "nums", ptr={"i": i}, ok=list(range(min(m, 4) + 1)))], vars={"i + nums[i]": i + x, "maxReach": m}, check=f"reach max({m}, {i}+{x})", en="Update the farthest reach.", hi="Sabse door update.", title=f"i = {i}"))
o.append(step(vars={"answer": "false"}, final=True, en="Index 4 unreachable.", hi="Index 4 unreachable."))
b = [step(arrays=[arr(A, "nums", hl=[0], ok=[1, 2, 3])], check="from 0 mark 1, 2, 3", en="Spread.", hi="Failao.", title="i = 0"),
     step(arrays=[arr(A, "nums", hl=[1], ok=[2, 3])], check="from 1 mark 2, 3", en="Nothing new.", hi="Naya kuch nahi.", title="i = 1"),
     step(arrays=[arr(A, "nums", hl=[3])], check="from 3 (value 0) mark nothing", en="Dead end.", hi="Dead end.", title="i = 3"),
     step(vars={"reach[4]": "false"}, final=True, en="false.", hi="false.")]
DRY = {"brute": {"input": "nums = [3, 2, 1, 0, 4]", "steps": b}, "optimal": {"input": "nums = [3, 2, 1, 0, 4]", "steps": o}}
