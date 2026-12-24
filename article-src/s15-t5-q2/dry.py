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

W = {}
for u, v, w in G["edges"]: W[(u, v)] = W[(v, u)] = w
V = 5; key = {u: None for u in G["nodes"]}; key[0] = 0; tree = []; par = {}; s1 = []; tot = 0
K = lambda: {u: ("∞" if key[u] is None else f"key {key[u]}") for u in G["nodes"] if u not in tree}
s1.append(gcard(G, hl=0, lab=K(), check="key[0] = 0, others ∞", en="Label = cheapest edge to the tree.", hi="Label = tree tak ka sabse sasta edge.", title="init"))
for _ in range(V):
    u = min((x for x in G["nodes"] if x not in tree and key[x] is not None), key=lambda x: key[x]); tree.append(u); tot += key[u]; msg = []
    for v in G["nodes"]:
        if v not in tree and (u, v) in W and (key[v] is None or W[(u, v)] < key[v]): key[v] = W[(u, v)]; par[v] = u; msg.append(f"{v}: {W[(u, v)]}")
    s1.append(gcard(G, hl=u, ok=tree[:-1], lab=K(), pe=[(par[x], x) for x in tree if x in par], vars={"sum": tot}, check=f"min key outside = {u} → add (sum {tot})" + ("; lower keys " + ", ".join(msg) if msg else ""), en="Bold = tree edges.", hi="Bold = tree edges.", title=f"add {u}"))
s1.append(gcard(G, ok=G["nodes"], pe=[(par[x], x) for x in par], vars={"answer": tot}, final=True, en="MST weight 5.", hi="MST weight 5."))
adj = {u: [] for u in G["nodes"]}
for u, v, w in G["edges"]: adj[u].append((v, w)); adj[v].append((u, w))
pq = [(0, 0, -1)]; tree = []; te = []; tot = 0; s2 = [gcard(G, hl=0, arrays=[lst(["(0,0)"], "heap (w,node)")], check="push (0, 0)", en="Start at node 0.", hi="Node 0 se shuru.", title="init")]
while pq:
    pq.sort(); w, u, p = pq.pop(0)
    hp = lst([f"({a},{b})" for a, b, _ in sorted(pq)] or ["∅"], "heap (w,node)")
    if u in tree:
        s2.append(gcard(G, hl=u, ok=tree, pe=te, arrays=[hp], vars={"sum": tot}, check=f"pop ({w},{u}) — {u} already in tree → skip", en="Would make a cycle.", hi="Cycle banti.", title="skip")); continue
    tree.append(u); tot += w
    if p >= 0: te.append((p, u))
    new = [(wt, v, u) for v, wt in adj[u] if v not in tree]; pq += new
    s2.append(gcard(G, hl=u, ok=tree[:-1], pe=te, arrays=[lst([f"({a},{b})" for a, b, _ in sorted(pq)] or ["∅"], "heap (w,node)")], vars={"sum": tot}, check=f"pop ({w},{u}) → add {u}" + (f" via {p}–{u}" if p >= 0 else "") + f", sum {tot}; push " + (", ".join(f"({a},{b})" for a, b, _ in new) or "nothing"), en="Bold = tree edges.", hi="Bold = tree edges.", title=f"add {u}"))
s2.append(gcard(G, ok=G["nodes"], pe=te, vars={"answer": tot}, final=True, en="4 edges, weight 5.", hi="4 edges, weight 5."))
DRY = {"brute": {"input": "V = 5, edges = [[0,1,2],[0,2,1],[1,2,1],[2,3,2],[3,4,1],[4,2,2]]", "steps": s1}, "optimal": {"input": "V = 5, edges = [[0,1,2],[0,2,1],[1,2,1],[2,3,2],[3,4,1],[4,2,2]]", "steps": s2}}
