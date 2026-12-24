from dryhelp import step, arr
R = [1, 3, 4, 5, 2]
L = [1] * 5; Rt = [1] * 5
for i in range(1, 5):
    if R[i] > R[i - 1]: L[i] = L[i - 1] + 1
for i in range(3, -1, -1):
    if R[i] > R[i + 1]: Rt[i] = Rt[i + 1] + 1
M = [max(a, b) for a, b in zip(L, Rt)]
b = [step(arrays=[arr(R, "ratings"), arr(L, "left", ok=list(range(5)))], en="Left rule.", hi="Left rule.", title="left pass"),
     step(arrays=[arr(R, "ratings"), arr(Rt, "right", ok=list(range(5)))], en="Right rule.", hi="Right rule.", title="right pass"),
     step(arrays=[arr(M, "max", ok=list(range(5)))], vars={"sum": sum(M)}, en="Bigger need wins.", hi="Bada need jeetta.", title="combine"),
     step(vars={"answer": sum(M)}, final=True, en="11.", hi="11.")]
bt = [step(arrays=[arr(L, "left")], en="Left pass.", hi="Left pass.", title="left")]
cur = 1; s = L[4]
for i in range(3, -1, -1):
    cur = cur + 1 if R[i] > R[i + 1] else 1; s += max(L[i], cur)
    bt.append(step(vars={"i": i, "cur": cur, "max(left, cur)": max(L[i], cur), "sum": s}, en="Running right value.", hi="Chalta right value.", title=f"i = {i}"))
bt.append(step(vars={"answer": s}, final=True, en="11.", hi="11."))
o = [step(arrays=[arr(R, "ratings", hl=[0])], vars={"sum": 1}, en="First child 1.", hi="Pehla bachcha 1.", title="start"),
     step(arrays=[arr(R, "ratings", hl=[1, 2, 3])], vars={"peak": 4, "sum": "1 + 2 + 3 + 4 = 10"}, check="up slope 1 → 3 → 4 → 5", en="Climb.", hi="Chadhai.", title="up"),
     step(arrays=[arr(R, "ratings", hl=[4])], vars={"down": 2, "sum": 11}, check="down slope 5 → 2: add 1", en="Fall.", hi="Utaar.", title="down"),
     step(vars={"down > peak?": "2 > 4? no"}, check="no fix", en="Peak already big enough.", hi="Peak kaafi bada.", title="fix"),
     step(vars={"answer": 11}, final=True, en="11.", hi="11.")]
DRY = {"brute": {"input": "ratings = [1, 3, 4, 5, 2]", "steps": b}, "better": {"input": "ratings = [1, 3, 4, 5, 2]", "steps": bt}, "optimal": {"input": "ratings = [1, 3, 4, 5, 2]", "steps": o}}
