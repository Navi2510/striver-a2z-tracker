from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque

Mx = [[1, 1, 0, 0, 0], [1, 1, 0, 0, 0], [0, 0, 1, 1, 0], [0, 0, 1, 1, 0], [0, 0, 0, 0, 1]]
G = dict(nodes=[0, 1, 2, 3, 4], edges=[[0, 1], [2, 3]], pos={0: (0, 0), 1: (0, 1), 2: (1.5, 0), 3: (1.5, 1), 4: (3, 0.5)})
vis = []; c = 0; steps = []
for i in range(5):
    if i in vis: continue
    c += 1; st = [i]; got = []
    while st:
        u = st.pop()
        if u in vis: continue
        vis.append(u); got.append(u)
        st += [v for v in range(5) if Mx[u][v] and v not in vis]
    steps.append(gcard(G, hl=got, ok=[x for x in vis if x not in got], lab={x: f"P{c}" for x in got}, vars={"provinces": c}, check=f"city {i} unvisited → new province {c}: DFS marks {got}", en="One traversal = one province.", hi="Ek traversal = ek province.", title=f"start {i}"))
steps.append(gcard(G, ok=vis, vars={"answer": c}, final=True, en="3 provinces.", hi="3 provinces."))
DRY = {"brute": {"input": "isConnected (5×5)", "steps": steps}, "optimal": {"input": "isConnected (5×5)", "steps": steps}}
