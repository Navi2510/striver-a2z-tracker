from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
G = dict(nodes=[0, 1, 2, 3, 4, 5], edges=[[0, 1], [0, 2], [1, 3], [1, 4], [2, 4], [4, 5]], pos={0: (1, 0), 1: (0, 1), 2: (2, 1), 3: (0, 2), 4: (1.5, 2), 5: (1.5, 3)})

adj = {u: [] for u in G["nodes"]}
for u, v in G["edges"]: adj[u].append(v); adj[v].append(u)
vis = {0}; q = deque([0]); res = []; lv = {0: 0}; steps = [gcard(G, hl=0, lab={0: "L0"}, arrays=[lst([0], "queue")], check="push 0, mark visited", en="Start.", hi="Start.", title="init")]
while q:
    u = q.popleft(); res.append(u); pushed = []
    for v in adj[u]:
        if v not in vis: vis.add(v); q.append(v); pushed.append(v); lv[v] = lv[u] + 1
    steps.append(gcard(G, hl=u, ok=res, dim=[x for x in G["nodes"] if x not in vis], lab={k: f"L{v}" for k, v in lv.items()}, pe=[(u, v) for v in pushed], arrays=[lst(list(q), "queue"), lst(res, "bfs", ok=list(range(len(res))))], check=f"pop {u}" + (f", push {pushed}" if pushed else ", no new neighbours"), en="Label = level.", hi="Label = level.", title=f"pop {u}"))
steps.append(gcard(G, ok=res, lab={k: f"L{v}" for k, v in lv.items()}, vars={"answer": str(res)}, final=True, en="Level by level.", hi="Level by level."))
DRY = {"optimal": {"input": "V = 6, edges = [[0,1],[0,2],[1,3],[1,4],[2,4],[4,5]]", "steps": steps}}
