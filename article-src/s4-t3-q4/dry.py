from dryhelp import mstep
M = [[4, 2, 5, 1], [9, 3, 2, 7], [3, 1, 8, 6]]; n, m = 3, 4
o = []; lo, hi = 0, m - 1
while lo <= hi:
    md = lo + (hi - lo) // 2; r = max(range(n), key=lambda i: M[i][md]); v = M[r][md]
    L = M[r][md - 1] if md > 0 else -1; R = M[r][md + 1] if md < m - 1 else -1
    dim = [(i, j) for i in range(n) for j in range(m) if j < lo or j > hi]
    if v > L and v > R:
        o.append(mstep(M, ok=[(r, md)], dim=dim, vars={"mid col": md, "max row": r, "left": L, "right": R}, check=f"{v} > {L} and {v} > {R} ✅ peak", en="Column max beats both sides.", hi="Column max dono side se bada.", title=f"cols [{lo}..{hi}], mid = {md}")); break
    o.append(mstep(M, hl=[(r, md)] + ([(r, md - 1)] if v < L else [(r, md + 1)]), dim=dim, vars={"mid col": md, "max row": r, "left": L, "right": R}, check=f"column {md} max = {v}; " + (f"left {L} > {v} → go left" if v < L else f"right {R} > {v} → go right"), en="Move towards the bigger neighbour.", hi="Bade padosi ki taraf.", title=f"cols [{lo}..{hi}], mid = {md}"))
    if v < L: hi = md - 1
    else: lo = md + 1
o.append(mstep(M, ok=[(1, 0)], vars={"answer": "[1, 0]"}, final=True, en="Peak 9 at (1, 0).", hi="Peak 9 (1, 0) pe."))
b = []
for i in range(n):
    for j in range(m):
        v = M[i][j]; nb = [M[x][y] for x, y in ((i-1, j), (i+1, j), (i, j-1), (i, j+1)) if 0 <= x < n and 0 <= y < m]
        ok = all(v > w for w in nb)
        b.append(mstep(M, ok=[(i, j)] if ok else None, hl=None if ok else [(i, j)], check=f"{v} vs neighbours {nb}: " + ("peak ✅" if ok else "no"), en="Check 4 neighbours.", hi="4 padosi check.", title=f"({i}, {j})"))
        if ok: break
    if ok: break
b.append(mstep(M, ok=[(i, j)], vars={"answer": f"[{i}, {j}]"}, final=True, en="First peak in row-major order: 5 at (0, 2).", hi="Row-major order me pehla peak: 5 (0, 2) pe."))
I = "mat = [[4,2,5,1],[9,3,2,7],[3,1,8,6]]"
DRY = {"brute": {"input": I, "steps": b}, "optimal": {"input": I, "steps": o}}
