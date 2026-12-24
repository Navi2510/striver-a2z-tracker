from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
G = dict(nodes=[0, 1, 2, 3, 4, 5], edges=[[0, 1], [0, 2], [1, 3], [1, 4], [2, 4], [4, 5]], pos={0: (1, 0), 1: (0, 1), 2: (2, 1), 3: (0, 2), 4: (1.5, 2), 5: (1.5, 3)})

adj = {u: [] for u in G["nodes"]}
for u, v in G["edges"]: adj[u].append(v); adj[v].append(u)
vis = set(); res = []; st = []; steps = []; tree_e = []
def D(u, par):
    vis.add(u); res.append(u); st.append(u)
    if par is not None: tree_e.append((par, u))
    steps.append(gcard(G, hl=u, ok=res, pe=list(tree_e), arrays=[lst(st, "call stack", hl=[len(st) - 1]), lst(res, "dfs", ok=list(range(len(res))))], check=f"visit {u}" + (f" (from {par})" if par is not None else ""), en="Go deeper.", hi="Aur gehra.", title=f"visit {u}"))
    for v in adj[u]:
        if v not in vis: D(v, u)
    st.pop()
    if st: steps.append(gcard(G, hl=st[-1], ok=res, pe=list(tree_e), arrays=[lst(st, "call stack", hl=[len(st) - 1]), lst(res, "dfs")], check=f"{u} finished → back to {st[-1]}", en="Back up, try the next neighbour.", hi="Wapas, agla neighbour.", title=f"back to {st[-1]}"))
D(0, None)
steps.append(gcard(G, ok=res, pe=tree_e, vars={"answer": str(res)}, final=True, en="Orange edges = DFS tree.", hi="Orange edges = DFS tree."))
DRY = {"optimal": {"input": "V = 6, edges = [[0,1],[0,2],[1,3],[1,4],[2,4],[4,5]]", "steps": steps}}
