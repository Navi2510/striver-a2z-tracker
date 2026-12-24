from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque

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

nodes = [1, 2, 3, 4, 5, 6, 7]; p = {u: u for u in nodes}; r = {u: 0 for u in nodes}; sz = {u: 1 for u in nodes}
def find(x):
    if p[x] == x: return x
    p[x] = find(p[x]); return p[x]
RK = False
def L(): return {u: (f"rank {r[u]}" if RK else f"size {sz[u]}") for u in nodes if p[u] == u}
steps = [gstep([forest(p, nodes, lab=L())], arrays=[lst([p[u] for u in nodes], "parent[1..7]")], check="every node is its own root", en="Each node starts as a separate group.", hi="Har node alag group se shuru.", title="init")]
for a, b in [(1, 2), (2, 3), (4, 5), (6, 7), (5, 6), (3, 7)]:
    if a == 3: steps.append(gstep([forest(p, nodes, hl=[find(3), find(7)], lab=L())], arrays=[lst([p[u] for u in nodes], "parent[1..7]")], check=f"same(3, 7)? find(3) = {find(3)}, find(7) = {find(7)} → different", en="Different roots → different groups.", hi="Alag roots → alag groups.", title="check"))
    x, y = find(a), find(b)
    if RK:
        if r[x] < r[y]: p[x] = y; why = f"rank {r[x]} < {r[y]} → {x} under {y}"
        elif r[y] < r[x]: p[y] = x; why = f"rank {r[y]} < {r[x]} → {y} under {x}"
        else: p[y] = x; r[x] += 1; why = f"equal ranks → {y} under {x}, rank[{x}] = {r[x]}"
    else:
        if sz[x] < sz[y]: why = f"size {sz[x]} < {sz[y]} → {x} under {y}, new size {sz[x] + sz[y]}"; p[x] = y; sz[y] += sz[x]
        else: why = f"size({y}) = {sz[y]} ≤ size({x}) = {sz[x]} → {y} under {x}, new size {sz[x] + sz[y]}"; p[y] = x; sz[x] += sz[y]
    steps.append(gstep([forest(p, nodes, hl=[a, b], lab=L())], arrays=[lst([p[u] for u in nodes], "parent[1..7]")], check=f"union({a}, {b}): roots {x}, {y} → {why}", en="Root attached under root.", hi="Root ke neeche root.", title=f"union({a},{b})"))
steps.append(gstep([forest(p, nodes, hl=[3, 7], lab=L())], arrays=[lst([p[u] for u in nodes], "parent[1..7]")], vars={"same(3,7)": "true", "root of 7": find(7)}, final=True, en="After find(7) path compression points 7 straight at the root.", hi="find(7) ke baad path compression 7 ko seedha root se jodta."))
DRY = {"size": {"input": "union (1,2) (2,3) (4,5) (6,7) (5,6), check (3,7), union (3,7)", "steps": steps}}
