from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque

mat = [[0, 0, 0], [0, 1, 0], [1, 1, 1]]; n, m = 3, 3
d = [["·"] * m for _ in range(n)]; q = deque()
for i in range(n):
    for j in range(m):
        if mat[i][j] == 0: d[i][j] = 0; q.append((i, j))
steps = [grid([r[:] for r in d], hl=list(q), check="all 0s start at distance 0", en="· = not reached yet.", hi="· = abhi nahi pahunche.", title="sources")]
lvl = 0
while q:
    new = []
    for _ in range(len(q)):
        i, j = q.popleft()
        for a, b in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            x, y = i + a, j + b
            if 0 <= x < n and 0 <= y < m and d[x][y] == "·": d[x][y] = d[i][j] + 1; q.append((x, y)); new.append((x, y))
    if new:
        lvl += 1; steps.append(grid([r[:] for r in d], hl=new, check=f"level {lvl}: {new} get distance {lvl}", en="First reach = shortest.", hi="Pehli baar = shortest.", title=f"level {lvl}"))
steps.append(grid(d, vars={"answer": str(d)}, final=True, en="Distances to the nearest 0.", hi="Sabse paas 0 ki doori."))
DRY = {"brute": {"input": "mat = [[0,0,0],[0,1,0],[1,1,1]]", "steps": steps}, "optimal": {"input": "mat = [[0,0,0],[0,1,0],[1,1,1]]", "steps": steps}}
