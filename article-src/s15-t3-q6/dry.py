from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
G = dict(nodes=[0, 1, 2, 3, 4, 5, 6], edges=[[0, 1], [0, 2], [1, 2], [1, 3], [2, 5], [3, 0], [4, 5]], pos={0: (0, 0), 1: (1, 0), 2: (2, 0.8), 3: (0.5, 1.2), 4: (3, 0), 5: (3, 1.6), 6: (1.5, 2)}, directed=True)

def ADJ(G):
    a = {u: [] for u in G["nodes"]}
    for e in G["edges"]: a[e[0]].append(e[1])
    return a
def kahn(G, what="topo"):
    adj = ADJ(G); ind = {u: 0 for u in G["nodes"]}
    for u in G["nodes"]:
        for v in adj[u]: ind[v] += 1
    q = deque(u for u in G["nodes"] if ind[u] == 0); order = []; gone = []
    L = lambda: {x: f"in {ind[x]}" for x in G["nodes"] if x not in order}
    steps = [gcard(G, hl=list(q), lab=L(), arrays=[lst(list(q), "queue"), lst(order, what)], check=f"indegree 0 (nothing must come before) → queue {list(q)}", en="Label = indegree = arrows coming in.", hi="Label = indegree = andar aate arrows.", title="indegree")]
    while q:
        u = q.popleft(); order.append(u); new = []
        for v in adj[u]:
            ind[v] -= 1; gone.append((u, v))
            if ind[v] == 0: q.append(v); new.append(v)
        steps.append(gcard(G, hl=u, ok=order[:-1], lab=L(), pe=[(u, v) for v in adj[u]], de=[e for e in gone if e[0] != u], arrays=[lst(list(q), "queue"), lst(order, what)],
            check=f"pop {u} → {what}; its arrows removed → " + (", ".join(f"{v}: in {ind[v]}" for v in adj[u]) or "no arrows") + (f"; new 0s {new} → queue" if new else ""),
            en="Removing u's arrows lowers the indegree of the nodes it points to.", hi="u ke arrows hatao → jinpe point karta unki indegree ghatti.", title=f"pop {u}"))
    return steps, order
def dfs_topo(G):
    adj = ADJ(G); vis = []; st = []; path = []; steps = []
    def D(u):
        vis.append(u); path.append(u)
        steps.append(gcard(G, hl=u, ok=[x for x in st], lab={x: "path" for x in path}, pe=list(zip(path, path[1:])), arrays=[lst(path, "dfs path"), lst(st[::-1], "stack (top first)")], check=f"enter {u}: go to unvisited arrows {[v for v in adj[u] if v not in vis]}", en="Label = on the current DFS path.", hi="Label = current DFS path pe.", title=f"dfs({u})"))
        for v in adj[u]:
            if v not in vis: D(v)
        path.pop(); st.append(u)
        steps.append(gcard(G, hl=u, ok=list(st), lab={x: "path" for x in path}, arrays=[lst(path, "dfs path"), lst(st[::-1], "stack (top first)")], check=f"{u} finished (everything after it is done) → push {u}", en="Pushed after all its descendants.", hi="Apne saare aage wale ke baad push.", title=f"push {u}"))
    for i in G["nodes"]:
        if i not in vis: D(i)
    return steps, st[::-1]
def dfs_states(G, keep=False):
    adj = ADJ(G); state = {u: 0 for u in G["nodes"]}; steps = []; st = []
    NM = {0: "new", 1: "path", 2: "done"}
    L = lambda: {x: NM[state[x]] for x in G["nodes"] if state[x]}
    def D(u):
        state[u] = 1
        steps.append(gcard(G, hl=u, ok=[x for x in G["nodes"] if state[x] == 2], lab=L(), arrays=[lst(st[::-1], "finish stack")], check=f"enter {u}: state = 1 (on path)", en="1 = on the current path, 2 = finished.", hi="1 = current path pe, 2 = khatam.", title=f"dfs({u})"))
        for v in adj[u]:
            if state[v] == 1:
                steps.append(gcard(G, hl=[u, v], lab=L(), pe=[(u, v)], arrays=[lst(st[::-1], "finish stack")], check=f"{u} → {v} and state[{v}] = 1 → CYCLE", en="Arrow back into the current path.", hi="Current path me wapas arrow.", title="cycle"))
                return False
            if state[v] == 0 and not D(v): return False
        state[u] = 2; st.append(u)
        steps.append(gcard(G, hl=u, ok=[x for x in G["nodes"] if state[x] == 2], lab=L(), arrays=[lst(st[::-1], "finish stack")], check=f"{u} finished → state 2, push", en="All arrows from here are cycle-free.", hi="Yahan se saare arrows cycle-free.", title=f"done {u}"))
        return True
    for i in G["nodes"]:
        if state[i] == 0 and not D(i):
            if not keep: return steps, False, state
    return steps, True, state

s1, _, state = dfs_states(G, keep=True)
safe = [u for u in G["nodes"] if state[u] == 2]
s1.append(gcard(G, ok=safe, hl=[u for u in G["nodes"] if state[u] == 1], lab={u: ("safe" if state[u] == 2 else "unsafe") for u in G["nodes"]}, vars={"answer": str(safe)}, final=True, en="State 2 = safe; nodes stuck at state 1 can loop.", hi="State 2 = safe; state 1 pe atke ghoom sakte."))
R = dict(nodes=G["nodes"], edges=[[v, u] for u, v in G["edges"]], pos=G["pos"], directed=True, name="reversed")
s2 = [gcard(G, extra=[], check="reverse every arrow", en="Original graph.", hi="Asli graph.", title="original")]
ks, order = kahn(R, "safe")
for s in ks:
    s["check"] = s["check"].replace("indegree 0 (nothing must come before)", "no outgoing arrows (terminal)")
s2 += ks
safe2 = sorted(order)
s2.append(gcard(R, ok=safe2, lab={u: ("safe" if u in safe2 else "unsafe") for u in R["nodes"]}, vars={"answer": str(safe2)}, final=True, en="0, 1, 3 never came out — they're on the cycle.", hi="0, 1, 3 kabhi nahi nikle — cycle pe."))
DRY = {"brute": {"input": "graph = [[1,2],[2,3],[5],[0],[5],[],[]]", "steps": s1}, "optimal": {"input": "graph = [[1,2],[2,3],[5],[0],[5],[],[]]", "steps": s2}}
