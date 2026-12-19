from dryhelp import mstep
M = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]; n, m, t = 3, 4, 16
b = []
for i in range(n):
    for j in range(m):
        hit = M[i][j] == t
        b.append(mstep(M, ok=[(i, j)] if hit else None, hl=None if hit else [(i, j)], check=f"{M[i][j]}" + (" == 16 ✅" if hit else ""), en="Next cell.", hi="Agla cell.", title=f"({i}, {j})"))
        if hit: break
    if hit: break
b.append(mstep(M, ok=[(1, 2)], vars={"answer": "true"}, final=True, en="Found.", hi="Mil gaya."))
bt = []
for i in range(n):
    inside = M[i][0] <= t <= M[i][-1]
    bt.append(mstep(M, hl=[(i, j) for j in range(m)], dim=[(r, j) for r in range(n) for j in range(m) if r != i], check=f"{M[i][0]} <= 16 <= {M[i][-1]}? " + ("yes → binary search this row" if inside else "no"), en="Range check.", hi="Range check.", title=f"row {i}"))
    if inside: break
bt.append(mstep(M, ok=[(1, 2)], dim=[(0, j) for j in range(4)] + [(2, j) for j in range(4)], vars={"answer": "true"}, final=True, en="Binary search in row 1 finds 16.", hi="Row 1 ki binary search me 16 mila."))
o = []; lo, hi = 0, n * m - 1
while lo <= hi:
    md = lo + (hi - lo) // 2; r, c = md // m, md % m; v = M[r][c]
    dim = [(x // m, x % m) for x in range(n * m) if x < lo or x > hi]
    o.append(mstep(M, ok=[(r, c)] if v == t else None, hl=None if v == t else [(r, c)], dim=dim, vars={"low": lo, "mid": md, "high": hi, "cell": f"({md}/4, {md}%4) = ({r}, {c})"}, check=f"matrix[{r}][{c}] = {v} " + ("== 16 ✅" if v == t else ("< 16 → low = mid + 1" if v < t else "> 16 → high = mid - 1")), en="Map mid to a cell.", hi="mid ko cell me badlo.", title=f"mid = {md}"))
    if v == t: break
    if v < t: lo = md + 1
    else: hi = md - 1
o.append(mstep(M, ok=[(1, 2)], vars={"answer": "true"}, final=True, en="3 probes for 12 cells.", hi="12 cells me 3 probes."))
I = "matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 16"
DRY = {"brute": {"input": I, "steps": b}, "better": {"input": I, "steps": bt}, "optimal": {"input": I, "steps": o}}
