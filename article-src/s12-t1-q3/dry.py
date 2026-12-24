from dryhelp import step, arr
V = 49; co = [1, 2, 5, 10, 20, 50, 100, 200, 500, 2000]; ans = []; o = []
for c in reversed(co):
    if V >= c:
        k = V // c; V -= k * c; ans += [c] * k
        o.append(step(arrays=[arr(ans, "ans", ok=list(range(len(ans))))], vars={"coin": c, "taken": k, "V left": V}, check=f"{c} fits {k} time(s)", en="Take it as many times as it fits.", hi="Jitni baar fit utni baar.", title=f"coin {c}"))
o.append(step(vars={"answer": str(ans)}, final=True, en="5 pieces.", hi="5 pieces."))
b = []; V = 49; ans = []
while V > 0:
    best = max(c for c in co if c <= V); V -= best; ans.append(best)
    b.append(step(vars={"best": best, "V left": V}, check=f"scan all coins → biggest ≤ {V + best} is {best}", en="One coin per scan.", hi="Har scan ek coin.", title=f"pick {best}"))
b.append(step(vars={"answer": str(ans)}, final=True, en="Same answer.", hi="Same answer."))
DRY = {"brute": {"input": "V = 49", "steps": b}, "optimal": {"input": "V = 49", "steps": o}}
