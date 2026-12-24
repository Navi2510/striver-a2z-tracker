from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque

Gd = [[1, 1, 0, 0, 0], [0, 1, 0, 0, 1], [1, 0, 0, 1, 1], [0, 0, 0, 0, 0], [1, 0, 1, 0, 1]]
n, m = 5, 5; vis = []; c = 0; steps = []
for i in range(n):
    for j in range(m):
        if Gd[i][j] == 1 and (i, j) not in vis:
            c += 1; st = [(i, j)]; got = []
            while st:
                r, cc = st.pop()
                if (r, cc) in vis: continue
                vis.append((r, cc)); got.append((r, cc))
                for dr in (-1, 0, 1):
                    for dc in (-1, 0, 1):
                        a, b = r + dr, cc + dc
                        if 0 <= a < n and 0 <= b < m and Gd[a][b] == 1 and (a, b) not in vis: st.append((a, b))
            steps.append(grid(Gd, hl=got, ok=[x for x in vis if x not in got], vars={"islands": c}, check=f"new land at ({i},{j}) → island {c}: {len(got)} cell(s)", en="Highlighted = cells of this island.", hi="Highlighted = is island ke cells.", title=f"island {c}"))
steps.append(grid(Gd, ok=vis, vars={"answer": c}, final=True, en="5 islands (diagonals count).", hi="5 islands (diagonal bhi)."))
DRY = {"brute": {"input": "5×5 grid", "steps": steps}, "optimal": {"input": "5×5 grid", "steps": steps}}
