from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque

g = [[1, 1, 0, 1, 1], [1, 0, 0, 0, 0], [0, 0, 0, 1, 1], [1, 1, 0, 1, 0]]; n, m = 4, 5; vis = []; shapes = []; steps = []
def D(r, c, r0, c0, sh):
    if not (0 <= r < n and 0 <= c < m) or g[r][c] == 0 or (r, c) in vis: return
    vis.append((r, c)); sh.append((r - r0, c - c0))
    D(r - 1, c, r0, c0, sh); D(r, c + 1, r0, c0, sh); D(r + 1, c, r0, c0, sh); D(r, c - 1, r0, c0, sh)
for i in range(n):
    for j in range(m):
        if g[i][j] == 1 and (i, j) not in vis:
            before = list(vis); sh = []; D(i, j, i, j, sh); new = sh not in shapes
            if new: shapes.append(sh)
            steps.append(grid(g, hl=[c for c in vis if c not in before], ok=before, vars={"distinct": len(shapes)}, check=f"island at ({i},{j}) → shape {sh} → " + ("new" if new else "seen before"), en="Offsets from the first cell.", hi="Pehle cell se offsets.", title=f"island ({i},{j})"))
steps.append(grid(g, ok=vis, vars={"answer": len(shapes)}, final=True, en="Unique shapes.", hi="Unique shapes."))
DRY = {"optimal": {"input": "4×5 grid", "steps": steps}}
