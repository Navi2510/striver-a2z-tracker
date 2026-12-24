from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque

G = dict(nodes=[0, 1, 2, 3, 4], edges=[[0, 1], [1, 2], [2, 3], [3, 0], [1, 3]], pos={0: (0, 0), 1: (1, 0), 2: (1, 1), 3: (0, 1), 4: (2, 0.5)})
adj = {u: [] for u in G["nodes"]}
for u, v in G["edges"]: adj[u].append(v); adj[v].append(u)
col = {}; steps = []; bad = [None]
def D(u, c):
    col[u] = c
    steps.append(gcard(G, hl=u, lab={k: ("A" if v == 0 else "B") for k, v in col.items()}, check=f"colour {u} = {'A' if c == 0 else 'B'}", en="Label = colour.", hi="Label = rang.", title=f"colour {u}"))
    for v in adj[u]:
        if v not in col:
            if not D(v, 1 - c): return False
        elif col[v] == c:
            bad[0] = (u, v)
            steps.append(gcard(G, hl=[u, v], pe=[(u, v)], lab={k: ("A" if x == 0 else "B") for k, x in col.items()}, check=f"{u} and {v} are neighbours with the same colour → NOT bipartite", en="Odd cycle 1–2–3.", hi="Odd cycle 1–2–3.", title="conflict")); return False
    return True
r = D(0, 0)
steps.append(gcard(G, lab={k: ("A" if v == 0 else "B") for k, v in col.items()}, vars={"answer": str(r).lower()}, final=True, en="Edge 1–3 makes a triangle.", hi="Edge 1–3 triangle banata."))
DRY = {"brute": {"input": "square 0–1–2–3 plus diagonal 1–3", "steps": steps}, "optimal": {"input": "square 0–1–2–3 plus diagonal 1–3", "steps": steps}}
