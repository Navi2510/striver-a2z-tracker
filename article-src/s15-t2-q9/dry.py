from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque

g = [[0, 0, 0, 0], [1, 0, 1, 0], [0, 1, 1, 0], [0, 0, 0, 0]]; n, m = 4, 4
q = deque((i, j) for i in range(n) for j in range(m) if (i in (0, n - 1) or j in (0, m - 1)) and g[i][j] == 1); vis = list(q)
steps = [grid(g, ok=vis, check=f"border land {vis} → queue", en="Green = can escape.", hi="Green = bhaag sakta.", title="sources")]
while q:
    i, j = q.popleft()
    for a, b in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        x, y = i + a, j + b
        if 0 <= x < n and 0 <= y < m and g[x][y] == 1 and (x, y) not in vis: vis.append((x, y)); q.append((x, y))
left = [(i, j) for i in range(n) for j in range(m) if g[i][j] == 1 and (i, j) not in vis]
steps.append(grid(g, ok=vis, hl=left, check=f"BFS done; unreached land {left}", en="Highlighted = enclaves.", hi="Highlighted = enclaves.", title="count"))
steps.append(grid(g, ok=vis, hl=left, vars={"answer": len(left)}, final=True, en="3.", hi="3."))
DRY = {"optimal": {"input": "grid = [[0,0,0,0],[1,0,1,0],[0,1,1,0],[0,0,0,0]]", "steps": steps}}
