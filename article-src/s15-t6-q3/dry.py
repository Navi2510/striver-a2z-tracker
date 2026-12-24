from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
G = dict(nodes=[0, 1, 2, 3, 4], edges=[[1, 0], [0, 2], [2, 1], [0, 3], [3, 4]], pos={0: (1, 0), 1: (0, 1), 2: (1, 1.4), 3: (2, 0), 4: (3, 0)}, directed=True)

adj = {u: [] for u in G["nodes"]}
for u, v in G["edges"]: adj[u].append(v)
R = {}
for s in G["nodes"]:
    seen = [s]; q = [s]
    while q:
        x = q.pop(0)
        for y in adj[x]:
            if y not in seen: seen.append(y); q.append(y)
    R[s] = set(seen)
done = []; cnt = 0; s1 = []
for i in G["nodes"]:
    if i in done: continue
    cnt += 1; grp = [j for j in G["nodes"] if j in R[i] and i in R[j]]; done += grp
    s1.append(gcard(G, hl=grp, ok=[x for x in done if x not in grp], lab={x: ("reach" if x in R[i] else "") for x in G["nodes"]}, vars={"SCCs": cnt}, check=f"from {i} reach {sorted(R[i])}; mutual with {i}: {grp}", en="Label = reachable from i.", hi="Label = i se pahunchne layak.", title=f"SCC {cnt}"))
s1.append(gcard(G, vars={"answer": cnt}, final=True, en="{0,1,2}, {3}, {4}.", hi="{0,1,2}, {3}, {4}."))
vis = []; st = []; s2 = []; path = []
def D(u):
    vis.append(u); path.append(u)
    for v in adj[u]:
        if v not in vis: D(v)
    path.pop(); st.append(u)
    s2.append(gcard(G, hl=u, ok=[x for x in vis if x != u], arrays=[lst(st[::-1], "finish stack (top first)")], check=f"{u} finished → push", en="Pass 1: push on finish.", hi="Pass 1: finish pe push.", title=f"finish {u}"))
for i in G["nodes"]:
    if i not in vis: D(i)
RG = dict(nodes=G["nodes"], edges=[[v, u] for u, v in G["edges"]], pos=G["pos"], directed=True)
s2.append(gcard(RG, arrays=[lst(st[::-1], "finish stack (top first)")], check="reverse every arrow", en="Pass 2 uses the reversed graph.", hi="Pass 2 ulte graph pe.", title="reverse"))
radj = {u: [] for u in G["nodes"]}
for u, v in RG["edges"]: radj[u].append(v)
vis2 = []; cnt = 0; order = st[::-1]
for u in order:
    if u in vis2:
        s2.append(gcard(RG, hl=u, ok=vis2, arrays=[lst(order, "pop order", hl=[order.index(u)])], vars={"SCCs": cnt}, check=f"pop {u}: already visited → skip", en="Part of an earlier SCC.", hi="Pehle wale SCC ka hissa.", title=f"pop {u}")); continue
    cnt += 1; grp = [u]; stk = [u]; vis2.append(u)
    while stk:
        x = stk.pop()
        for y in radj[x]:
            if y not in vis2: vis2.append(y); stk.append(y); grp.append(y)
    s2.append(gcard(RG, hl=grp, ok=[x for x in vis2 if x not in grp], arrays=[lst(order, "pop order", hl=[order.index(u)])], vars={"SCCs": cnt}, check=f"pop {u}: DFS on reversed graph visits {sorted(grp)} → SCC #{cnt}", en="Can't leak into other SCCs.", hi="Dusre SCC me nahi bhaag sakta.", title=f"SCC {cnt}"))
s2.append(gcard(RG, ok=G["nodes"], vars={"answer": cnt}, final=True, en="3 SCCs.", hi="3 SCCs."))
DRY = {"brute": {"input": "V = 5, edges = [[1,0],[0,2],[2,1],[0,3],[3,4]]", "steps": s1}, "optimal": {"input": "V = 5, edges = [[1,0],[0,2],[2,1],[0,3],[3,4]]", "steps": s2}}
