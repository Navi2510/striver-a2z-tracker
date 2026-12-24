from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
G = dict(nodes=['0,0', '0,1', '1,0', '1,2', '2,1', '2,2'], edges=[['0,0', '0,1'], ['0,0', '1,0'], ['0,1', '2,1'], ['1,0', '1,2'], ['1,2', '2,2'], ['2,1', '2,2']], pos={'0,0': (0, 0), '0,1': (1, 0), '1,0': (0, 1), '1,2': (2, 1), '2,1': (1, 2), '2,2': (2, 2)})
ST = [[0, 0], [0, 1], [1, 0], [1, 2], [2, 1], [2, 2]]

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

vis = []; groups = 0; s1 = []
adj = {u: [] for u in G["nodes"]}
for u, v in G["edges"]: adj[u].append(v); adj[v].append(u)
for s in G["nodes"]:
    if s in vis: continue
    groups += 1; grp = [s]; vis.append(s); st = [s]
    while st:
        x = st.pop()
        for y in adj[x]:
            if y not in vis: vis.append(y); st.append(y); grp.append(y)
    s1.append(gcard(G, hl=grp, ok=[x for x in vis if x not in grp], vars={"groups": groups}, check=f"DFS from stone ({s}) reaches {len(grp)} stones", en="Edges = shared row or column.", hi="Edges = same row ya column.", title=f"group {groups}"))
s1.append(gcard(G, ok=G["nodes"], vars={"answer": 6 - groups}, final=True, en="6 stones − 1 group = 5.", hi="6 stones − 1 group = 5."))
R = ["r0", "r1", "r2", "c0", "c1", "c2"]; RP = {"r0": (0, 0), "r1": (0, 1), "r2": (0, 2), "c0": (2, 0), "c1": (2, 1), "c2": (2, 2)}
d = DS(R); done = []; s2 = [gstep([graph(R, [], pos=RP, name="rows (left) and columns (right) are nodes"), d.F()], check="rows r0–r2, columns c0–c2", en="Each stone will be an edge row–column.", hi="Har stone row–column edge banega.", title="nodes")]
for r, c in ST:
    d.unite(f"r{r}", f"c{c}"); done.append([f"r{r}", f"c{c}"])
    s2.append(gstep([graph(R, done, pos=RP, hl=[f"r{r}", f"c{c}"], pe=[(f"r{r}", f"c{c}")], name="stone = edge"), d.F(hl=[f"r{r}", f"c{c}"])], check=f"stone ({r},{c}) → union(r{r}, c{c})", en="Rows/columns linked by stones.", hi="Stones se jude rows/columns.", title=f"stone ({r},{c})"))
roots = [x for x in R if d.find(x) == x]
s2.append(gstep([graph(R, done, pos=RP, ok=R), d.F(hl=roots)], vars={"groups": len(roots), "answer": 6 - len(roots)}, final=True, en="One group → 6 − 1 = 5.", hi="Ek group → 6 − 1 = 5."))
DRY = {"brute": {"input": "stones = [[0,0],[0,1],[1,0],[1,2],[2,1],[2,2]]", "steps": s1}, "optimal": {"input": "stones = [[0,0],[0,1],[1,0],[1,2],[2,1],[2,2]]", "steps": s2}}
