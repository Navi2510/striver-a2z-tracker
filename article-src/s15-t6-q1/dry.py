from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
G = dict(nodes=[0, 1, 2, 3, 4, 5], edges=[[0, 1], [1, 2], [2, 0], [1, 3], [3, 4], [4, 5], [5, 3]], pos={0: (0, 0), 2: (0, 1.4), 1: (1, 0.7), 3: (2.2, 0.7), 4: (3.2, 0), 5: (3.2, 1.4)})

def ADJU(G):
    a = {u: [] for u in G["nodes"]}
    for u, v in G["edges"]: a[u].append(v); a[v].append(u)
    return a

adj = ADJU(G); s1 = []; res = []
for i, (u, v) in enumerate(G["edges"]):
    rest = [e for j, e in enumerate(G["edges"]) if j != i]; a = {x: [] for x in G["nodes"]}
    for x, y in rest: a[x].append(y); a[y].append(x)
    seen = {u}; st = [u]
    while st:
        x = st.pop()
        for y in a[x]:
            if y not in seen: seen.add(y); st.append(y)
    br = v not in seen
    if br: res.append([u, v])
    s1.append(gcard(G, hl=[u, v], ok=[x for x in seen if x not in (u, v)], de=[(u, v)], vars={"bridges": str(res)}, check=f"remove {u}–{v}: from {u} we " + ("can NOT reach " + str(v) + " → bridge" if br else f"still reach {v}"), en="Faded edge = removed; green = reachable from u.", hi="Faded edge = hataya; green = u se pahunchne layak.", title=f"cut {u}–{v}"))
s1.append(gcard(G, pe=[(1, 3)], vars={"answer": str(res)}, final=True, en="Only 1–3.", hi="Sirf 1–3."))
tin = {}; low = {}; timer = [0]; s2 = []; br = []; tree = []
L = lambda: {x: f"{tin[x]}/{low[x]}" for x in tin}
def D(u, p):
    timer[0] += 1; tin[u] = low[u] = timer[0]
    s2.append(gcard(G, hl=u, ok=[x for x in tin if x != u], lab=L(), pe=tree + br, check=f"visit {u}: tin = low = {tin[u]}", en="Label = tin/low.", hi="Label = tin/low.", title=f"visit {u}"))
    for v in adj[u]:
        if v == p: continue
        if v not in tin:
            tree.append((u, v)); D(v, u); old = low[u]; low[u] = min(low[u], low[v])
            isb = low[v] > tin[u]
            if isb: br.append((u, v))
            s2.append(gcard(G, hl=[u, v], ok=[x for x in tin if x not in (u, v)], lab=L(), pe=tree, de=[], check=f"back from {v}: low[{u}] = min({old}, {low[v]}) = {low[u]}; low[{v}] = {low[v]} " + (f"> tin[{u}] = {tin[u]} → BRIDGE {u}–{v}" if isb else f"≤ tin[{u}] = {tin[u]} → not a bridge"), en="A subtree that can't climb above u means u–v is a bridge.", hi="Subtree u se upar na chadh sake to u–v bridge.", title=f"{u}–{v}"))
        else:
            old = low[u]; low[u] = min(low[u], tin[v])
            s2.append(gcard(G, hl=[u, v], ok=[x for x in tin if x not in (u, v)], lab=L(), pe=tree, check=f"{u} sees visited {v} (back edge): low[{u}] = min({old}, tin[{v}] = {tin[v]}) = {low[u]}", en="Back edge = a detour upward.", hi="Back edge = upar ka detour.", title="back edge"))
D(0, -1)
s2.append(gcard(G, lab=L(), pe=br, vars={"answer": str([list(b) for b in br])}, final=True, en="Bold = bridge.", hi="Bold = bridge."))
DRY = {"brute": {"input": "n = 6, edges = [[0,1],[1,2],[2,0],[1,3],[3,4],[4,5],[5,3]]", "steps": s1}, "optimal": {"input": "n = 6, edges = [[0,1],[1,2],[2,0],[1,3],[3,4],[4,5],[5,3]]", "steps": s2}}
