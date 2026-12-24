from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
G = dict(nodes=[0, 1, 2, 3, 4], edges=[[0, 1, 2], [0, 2, 1], [1, 2, 1], [2, 3, 2], [3, 4, 1], [4, 2, 2]], pos={0: (0, 0), 1: (2, 0), 2: (1, 1), 3: (0, 2), 4: (2, 2)})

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

es = sorted(G["edges"], key=lambda e: e[2]); d = DS(G["nodes"]); take = []; skip = []; tot = 0
steps = [gcard(G, arrays=[lst([f"{u}–{v}({w})" for u, v, w in es], "sorted edges")], extra=[d.F()], check="sort edges by weight", en="Right: DSU forest.", hi="Right: DSU forest.", title="sort")]
for i, (u, v, w) in enumerate(es):
    if d.unite(u, v): take.append((u, v)); tot += w; msg = f"{u}–{v} ({w}): different groups → take, sum {tot}"
    else: skip.append((u, v)); msg = f"{u}–{v} ({w}): same group (root {d.find(u)}) → skip, would make a cycle"
    steps.append(gcard(G, hl=[u, v], pe=take, de=skip, arrays=[lst([f"{a}–{b}({c})" for a, b, c in es], "sorted edges", hl=[i])], vars={"sum": tot}, extra=[d.F(hl=[u, v])], check=msg, en="Bold = taken, faded = skipped.", hi="Bold = liya, faded = chhoda.", title=f"edge {u}–{v}"))
steps.append(gcard(G, ok=G["nodes"], pe=take, de=skip, vars={"answer": tot}, final=True, en="Same MST weight as Prim.", hi="Prim jaisa hi MST weight."))
DRY = {"optimal": {"input": "V = 5, edges = [[0,1,2],[0,2,1],[1,2,1],[2,3,2],[3,4,1],[4,2,2]]", "steps": steps}}
