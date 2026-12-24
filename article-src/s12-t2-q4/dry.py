from dryhelp import step, arr
A = [900, 940, 950, 1100, 1500, 1800]; D = sorted([910, 1200, 1120, 1130, 1900, 2000])
i = j = c = ans = 0; o = []
while i < len(A):
    if A[i] <= D[j]: c += 1; m = f"arr {A[i]} ≤ dep {D[j]} → train in"; i += 1
    else: c -= 1; m = f"arr {A[i]} > dep {D[j]} → train out"; j += 1
    ans = max(ans, c)
    o.append(step(arrays=[arr(A, "arr", ptr={"i": min(i, 5)}), arr(D, "dep", ptr={"j": j})], vars={"cnt": c, "ans": ans}, check=m, en="Earlier event first.", hi="Pehla event pehle.", title=m.split("→")[1].strip()))
o.append(step(vars={"answer": ans}, final=True, en="3 platforms.", hi="3 platforms."))
b = [step(vars={"at 900": 1, "at 940": 1, "at 950": 2}, check="count trains present at each arrival", en="Scan all trains each time.", hi="Har baar saari trains scan.", title="first three"),
     step(vars={"at 1100": 3}, check="trains 940-1200, 950-1120, 1100-1130 present", en="Peak.", hi="Peak.", title="1100"),
     step(vars={"at 1500": 1, "at 1800": 2}, en="Smaller.", hi="Kam.", title="rest"),
     step(vars={"answer": 3}, final=True, en="Max = 3.", hi="Max = 3.")]
DRY = {"brute": {"input": "arr = [900, 940, 950, 1100, 1500, 1800], dep = [910, 1200, 1120, 1130, 1900, 2000]", "steps": b}, "optimal": {"input": "arr = [900, 940, 950, 1100, 1500, 1800], dep = [910, 1200, 1120, 1130, 1900, 2000]", "steps": o}}
