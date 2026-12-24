from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque

g = [[2, 1, 1], [1, 1, 0], [0, 1, 1]]; n, m = 3, 3
q = deque((i, j) for i in range(n) for j in range(m) if g[i][j] == 2); fresh = sum(r.count(1) for r in g); t = 0
steps = [grid(g, hl=list(q), vars={"minute": 0, "fresh": fresh}, check="queue ← all rotten oranges", en="2 = rotten.", hi="2 = sada.", title="minute 0")]
while q and fresh:
    new = []
    for _ in range(len(q)):
        i, j = q.popleft()
        for a, b in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            x, y = i + a, j + b
            if 0 <= x < n and 0 <= y < m and g[x][y] == 1: g[x][y] = 2; fresh -= 1; q.append((x, y)); new.append((x, y))
    t += 1
    steps.append(grid([r[:] for r in g], hl=new, vars={"minute": t, "fresh": fresh}, check=f"minute {t}: rot {new}", en="One BFS level = one minute.", hi="Ek level = ek minute.", title=f"minute {t}"))
steps.append(grid(g, vars={"answer": t if fresh == 0 else -1}, final=True, en="No fresh left.", hi="Koi fresh nahi bacha."))
DRY = {"brute": {"input": "grid = [[2,1,1],[1,1,0],[0,1,1]]", "steps": steps}, "optimal": {"input": "grid = [[2,1,1],[1,1,0],[0,1,1]]", "steps": steps}}
