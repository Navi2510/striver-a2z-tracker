from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque

G = dict(nodes=[0, 1, 2, 3, 4, 5], edges=[[0, 1], [1, 2], [2, 3], [3, 4], [1, 4], [4, 5]], pos={0: (0, 0), 1: (1, 0), 2: (2, 0), 3: (2, 1), 4: (1, 1), 5: (1, 2)})
adj = {u: [] for u in G["nodes"]}
for u, v in G["edges"]: adj[u].append(v); adj[v].append(u)
steps = []; vis = []; par = {}; found = [None]
if False:
    q = deque([(0, -1)]); vis.append(0)
    while q and not found[0]:
        u, p = q.popleft()
        for v in adj[u]:
            if v not in vis:
                vis.append(v); q.append((v, u)); par[v] = u
                steps.append(gcard(G, hl=v, ok=vis, pe=[(a, b) for a, b in par.items()], lab={k: f"p={x}" for k, x in par.items()}, arrays=[lst([f"{a}(p{b})" for a, b in q], "queue")], check=f"from {u}: {v} unvisited → visit, parent {u}", en="Label = parent.", hi="Label = parent.", title=f"{u} → {v}"))
            elif v != p:
                found[0] = (u, v)
                steps.append(gcard(G, hl=[u, v], ok=vis, pe=[(a, b) for a, b in par.items()], lab={k: f"p={x}" for k, x in par.items()}, check=f"from {u}: {v} already visited and not its parent ({p}) → CYCLE", en="Two routes met.", hi="Do raaste mile.", title="cycle")); break
else:
    def D(u, p):
        vis.append(u)
        for v in adj[u]:
            if found[0]: return
            if v not in vis:
                par[v] = u
                steps.append(gcard(G, hl=v, ok=vis, pe=[(a, b) for a, b in par.items()], lab={k: f"p={x}" for k, x in par.items()}, check=f"dfs {u} → {v} (parent {u})", en="Go deeper.", hi="Gehra jao.", title=f"{u} → {v}"))
                D(v, u)
            elif v != p:
                found[0] = (u, v)
                steps.append(gcard(G, hl=[u, v], ok=vis, pe=[(a, b) for a, b in par.items()], lab={k: f"p={x}" for k, x in par.items()}, check=f"at {u}: {v} visited and not the parent ({p}) → CYCLE", en="Back edge found.", hi="Back edge mila.", title="cycle")); return
    D(0, -1)
steps.append(gcard(G, ok=vis, vars={"answer": "true"}, final=True, en="Cycle exists.", hi="Cycle hai."))
DRY = {"optimal": {"input": "V = 6, edges = [[0,1],[1,2],[2,3],[3,4],[1,4],[4,5]]", "steps": steps}}
