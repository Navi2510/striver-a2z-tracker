from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
G = dict(nodes=[0, 1, 2, 3, 4], edges=[[0, 1], [1, 4], [2, 4], [3, 4], [2, 3]], pos={0: (0, 0), 1: (1, 0), 4: (2, 0), 2: (3, -0.6), 3: (3, 0.6)})

def ADJU(G):
    a = {u: [] for u in G["nodes"]}
    for u, v in G["edges"]: a[u].append(v); a[v].append(u)
    return a

adj = ADJU(G)
def comps(rem):
    seen = set(); c = 0
    for i in G["nodes"]:
        if i == rem or i in seen: continue
        c += 1; seen.add(i); st = [i]
        while st:
            x = st.pop()
            for y in adj[x]:
                if y != rem and y not in seen: seen.add(y); st.append(y)
    return c
base = comps(-1); res = []; s1 = [gcard(G, vars={"base components": base}, check=f"components with every node: {base}", en="Baseline.", hi="Baseline.", title="base")]
for x in G["nodes"]:
    c = comps(x)
    if c > base: res.append(x)
    s1.append(gcard(G, hl=x, dim=[x], de=[(u, v) for u, v in G["edges"] if x in (u, v)], vars={"components": c, "answer so far": str(res)}, check=f"remove {x}: {c} component(s) " + (f"> {base} → articulation point" if c > base else f"= {base} → fine"), en="Faded = removed node and its edges.", hi="Faded = hataya node aur edges.", title=f"remove {x}"))
s1.append(gcard(G, hl=res, vars={"answer": str(res or [-1])}, final=True, en="1 and 4.", hi="1 aur 4."))
tin = {}; low = {}; timer = [0]; mark = []; s2 = []; tree = []
L = lambda: {x: f"{tin[x]}/{low[x]}" for x in tin}
def D(u, p):
    timer[0] += 1; tin[u] = low[u] = timer[0]; ch = 0
    s2.append(gcard(G, hl=u, ok=[x for x in tin if x != u], lab=L(), pe=tree, check=f"visit {u}: tin = low = {tin[u]}", en="Label = tin/low.", hi="Label = tin/low.", title=f"visit {u}"))
    for v in adj[u]:
        if v == p: continue
        if v not in tin:
            tree.append((u, v)); D(v, u); low[u] = min(low[u], low[v]); ch += 1
            cut = low[v] >= tin[u] and p != -1
            if cut and u not in mark: mark.append(u)
            s2.append(gcard(G, hl=[u, v], ok=[x for x in tin if x not in (u, v)], lab=L(), pe=tree, check=f"back from {v}: low[{v}] = {low[v]} " + ((f"≥ tin[{u}] = {tin[u]} → {u} is an articulation point") if cut else (f"(u is root — use child count)" if p == -1 else f"< tin[{u}] = {tin[u]} → {v}'s subtree has another way up")), en="Child rule for non-root nodes.", hi="Non-root nodes ke liye child rule.", title=f"{u}–{v}"))
        else:
            low[u] = min(low[u], tin[v])
            s2.append(gcard(G, hl=[u, v], ok=[x for x in tin if x not in (u, v)], lab=L(), pe=tree, check=f"back edge {u}–{v}: low[{u}] = {low[u]}", en="A detour upward.", hi="Upar ka detour.", title="back edge"))
    if p == -1:
        s2.append(gcard(G, hl=u, lab=L(), pe=tree, check=f"root {u} has {ch} DFS child(ren) → " + ("articulation point" if ch > 1 else "not an articulation point"), en="Root rule: 2+ children.", hi="Root rule: 2+ children.", title="root"))
        if ch > 1: mark.append(u)
D(0, -1)
s2.append(gcard(G, hl=sorted(mark), lab=L(), vars={"answer": str(sorted(mark) or [-1])}, final=True, en="Highlighted = articulation points.", hi="Highlighted = articulation points."))
DRY = {"brute": {"input": "V = 5, edges = [[0,1],[1,4],[2,4],[3,4],[2,3]]", "steps": s1}, "optimal": {"input": "V = 5, edges = [[0,1],[1,4],[2,4],[3,4],[2,3]]", "steps": s2}}
