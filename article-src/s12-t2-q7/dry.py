from dryhelp import step, arr
A = sorted([4, 3, 7, 1, 2]); t = w = 0; o = [step(arrays=[arr(A, "sorted bt")], en="Sort.", hi="Sort.", title="sort")]
for i, x in enumerate(A):
    o.append(step(arrays=[arr(A, "bt", hl=[i], ok=list(range(i)))], vars={"waits": t, "total wait": w + t, "time after": t + x}, check=f"job {x} waits {t}", en="Wait = start time.", hi="Wait = start time.", title=f"job {x}"))
    w += t; t += x
o.append(step(vars={"answer": f"{w} / 5 = {w // 5}"}, final=True, en="4.", hi="4."))
b = [step(vars={"pick": 1, "wait": 0}, check="scan [4, 3, 7, 1, 2] → 1", en="Shortest.", hi="Sabse chhota.", title="t = 0"),
     step(vars={"pick": 2, "wait": 1}, check="scan rest → 2", en="Shortest left.", hi="Bacha chhota.", title="t = 1"),
     step(vars={"pick": 3, "wait": 3}, en="Next.", hi="Agla.", title="t = 3"),
     step(vars={"pick": 4, "wait": 6}, en="Next.", hi="Agla.", title="t = 6"),
     step(vars={"pick": 7, "wait": 10}, en="Last.", hi="Aakhri.", title="t = 10"),
     step(vars={"answer": "20 / 5 = 4"}, final=True, en="4.", hi="4.")]
DRY = {"brute": {"input": "bt = [4, 3, 7, 1, 2]", "steps": b}, "optimal": {"input": "bt = [4, 3, 7, 1, 2]", "steps": o}}
