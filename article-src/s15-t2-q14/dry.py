from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque

G = dict(nodes=[0, 1, 2, 3, 4, 5], edges=[[0, 1], [1, 2], [2, 3], [3, 4], [4, 2], [0, 5]], pos={0: (0, 0), 1: (1, 0), 2: (2, 0), 3: (3, 0.5), 4: (2, 1), 5: (0, 1)}, directed=True)
adj = {u: [] for u in G["nodes"]}
for u, v in G["edges"]: adj[u].append(v)
vis = []; path = []; steps = []; found = [False]
def D(u):
    vis.append(u); path.append(u)
    steps.append(gcard(G, hl=u, ok=[x for x in vis if x not in path], lab={x: "path" for x in path}, pe=list(zip(path, path[1:])), arrays=[lst(path, "onPath")], check=f"enter {u} → onPath", en="Label = on the current path.", hi="Label = current path pe.", title=f"enter {u}"))
    for v in adj[u]:
        if v not in vis:
            if D(v): return True
        elif v in path:
            steps.append(gcard(G, hl=[u, v], lab={x: "path" for x in path}, pe=list(zip(path, path[1:])) + [(u, v)], arrays=[lst(path, "onPath")], check=f"{u} → {v} and {v} is on the current path → CYCLE", en="Came back along arrows.", hi="Arrows ke saath wapas aaye.", title="cycle")); return True
    path.pop()
    steps.append(gcard(G, hl=u, ok=[x for x in vis if x not in path], lab={x: "path" for x in path}, arrays=[lst(path, "onPath")], check=f"{u} done → remove from path", en="Finished branch.", hi="Branch khatam.", title=f"exit {u}"))
    return False
r = D(0)
steps.append(gcard(G, ok=vis, vars={"answer": str(r).lower()}, final=True, en="2 → 3 → 4 → 2.", hi="2 → 3 → 4 → 2."))
DRY = {"optimal": {"input": "V = 6, edges = [[0,1],[1,2],[2,3],[3,4],[4,2],[0,5]]", "steps": steps}}
