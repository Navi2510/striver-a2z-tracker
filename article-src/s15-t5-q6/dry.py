from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
G = dict(nodes=[0, 1, 2, 3, 4, 5], edges=[[0, 1], [0, 2], [0, 3], [1, 2], [1, 3]], pos={0: (0, 0), 1: (1, 0), 2: (0, 1), 3: (1, 1), 4: (2.2, 0), 5: (2.2, 1)})

def forest(par, nodes, name="DSU forest (arrow = child → parent)", hl=(), lab=None):
    kids = {u: [] for u in nodes}; roots = []
    for u in nodes:
        if par[u] == u: roots.append(u)
        else: kids[par[u]].append(u)
    pos = {}; x = [0]
    def place(u, d):
        if not kids[u]: pos[u] = (x[0], d); x[0] += 1; return pos[u][0]
        xs = [place(c, d + 1) for c in kids[u]]; pos[u] = ((xs[0] + xs[-1]) / 2, d); return pos[u][0]
    for r in roots: place(r, 0)
    return graph(nodes, [[u, par[u]] for u in nodes if par[u] != u], directed=True, pos=pos, name=name, hl=list(hl), lab=lab)
class DS:
    def __init__(s, nodes): s.p = {u: u for u in nodes}; s.sz = {u: 1 for u in nodes}; s.nodes = list(nodes)
    def find(s, x):
        if s.p[x] == x: return x
        s.p[x] = s.find(s.p[x]); return s.p[x]
    def unite(s, a, b):
        a, b = s.find(a), s.find(b)
        if a == b: return False
        if s.sz[a] < s.sz[b]: a, b = b, a
        s.p[b] = a; s.sz[a] += s.sz[b]; return True
    def F(s, hl=(), name="DSU forest (arrow = child → parent)"): return forest(s.p, s.nodes, name, hl, {u: f"sz {s.sz[u]}" for u in s.nodes if s.p[u] == u})
def MAT(rows, name=None, hl=(), ok=()):
    m = {"vals": [list(r) for r in rows]}
    if name: m["name"] = name
    if hl: m["hl"] = [list(x) for x in hl]
    if ok: m["ok"] = [list(x) for x in ok]
    return {"grid": m}

adj = {u: [] for u in G["nodes"]}
for u, v in G["edges"]: adj[u].append(v); adj[v].append(u)
vis = []; comps = 0; s1 = [gcard(G, check="5 cables ≥ n − 1 = 5 → possible", en="Enough cables.", hi="Cables kaafi.", title="check")]
for i in G["nodes"]:
    if i in vis: continue
    comps += 1; st = [i]; vis.append(i); grp = [i]
    while st:
        x = st.pop()
        for y in adj[x]:
            if y not in vis: vis.append(y); st.append(y); grp.append(y)
    s1.append(gcard(G, hl=grp, ok=[x for x in vis if x not in grp], vars={"components": comps}, check=f"new component from {i}: {sorted(grp)}", en="DFS marks the whole group.", hi="DFS poora group mark.", title=f"group {comps}"))
s1.append(gcard(G, ok=G["nodes"], vars={"answer": comps - 1}, final=True, en="3 groups → 2 moves.", hi="3 groups → 2 moves."))
d = DS(G["nodes"]); extra = 0; spare = []; s2 = [gcard(G, extra=[d.F()], check="each computer alone", en="Right: DSU forest.", hi="Right: DSU forest.", title="init")]
for u, v in G["edges"]:
    if d.unite(u, v): msg = f"cable {u}–{v}: joins two groups"
    else: extra += 1; spare.append((u, v)); msg = f"cable {u}–{v}: already same group → spare (extra = {extra})"
    s2.append(gcard(G, hl=[u, v], pe=spare, vars={"extra": extra}, extra=[d.F(hl=[u, v])], check=msg, en="Bold = spare cables.", hi="Bold = faltu cables.", title=f"cable {u}–{v}"))
roots = [x for x in G["nodes"] if d.find(x) == x]
s2.append(gcard(G, hl=roots, pe=spare, vars={"groups": len(roots), "extra": extra, "answer": len(roots) - 1}, extra=[d.F(hl=roots)], final=True, en=f"{len(roots)} groups need {len(roots) - 1} cables; {extra} spare → enough.", hi=f"{len(roots)} groups ko {len(roots) - 1} cables; {extra} faltu → kaafi."))
DRY = {"brute": {"input": "n = 6, connections = [[0,1],[0,2],[0,3],[1,2],[1,3]]", "steps": s1}, "optimal": {"input": "n = 6, connections = [[0,1],[0,2],[0,3],[1,2],[1,3]]", "steps": s2}}
