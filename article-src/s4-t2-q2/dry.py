from dryhelp import step
n, m = 3, 27
def pw(x):
    p = 1; seq = []
    for _ in range(n):
        p *= x; seq.append(p)
        if p > m: return 2, seq
    return (1 if p == m else 0), seq
V = list(range(1, m + 1)); o = []; lo, hi = 1, m
while lo <= hi:
    mid = lo + (hi - lo) // 2; r, seq = pw(mid); dim = [i - 1 for i in V if i < lo or i > hi]
    word = {1: "== 27 ✅", 0: "< 27 → go right", 2: "> 27 → go left"}[r]
    o.append(step(V, name="x", ptr={"L": lo - 1, "M": mid - 1, "H": hi - 1}, ok=[mid - 1] if r == 1 else None, hl=None if r == 1 else [mid - 1], dim=dim, vars={"products": " → ".join(map(str, seq))}, check=f"{mid}^3: {word}" + (" (stopped early)" if r == 2 and len(seq) < n else ""), en="Early-stop power.", hi="Early-stop power.", title=f"low={lo}, high={hi}, mid={mid}"))
    if r == 1: break
    if r == 0: lo = mid + 1
    else: hi = mid - 1
o.append(step(V, name="x", ok=[2], vars={"answer": 3}, final=True, en="3³ = 27.", hi="3³ = 27."))
b = []
for x in range(1, 5):
    r, seq = pw(x)
    b.append(step(V[:6], name="x", ptr={"i": x - 1}, ok=[x - 1] if r == 1 else None, hl=None if r == 1 else [x - 1], vars={"products": " → ".join(map(str, seq))}, check=f"{x}^3 = {seq[-1]}" + (" ✅" if r == 1 else ""), en="Try next x.", hi="Agla x.", title=f"x = {x}"))
    if r == 1: break
b.append(step(V[:6], name="x", ok=[2], vars={"answer": 3}, final=True, en="Found.", hi="Mil gaya."))
I = "n = 3, m = 27"
DRY = {"brute": {"input": I, "steps": b}, "optimal": {"input": I, "steps": o}}
