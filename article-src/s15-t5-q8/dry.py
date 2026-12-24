from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
ACC = [['John', 'johnsmith@mail.com', 'john_newyork@mail.com'], ['John', 'johnsmith@mail.com', 'john00@mail.com'], ['Mary', 'mary@mail.com'], ['John', 'johnnybravo@mail.com']]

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

N = [0, 1, 2, 3]; P = {0: (0, 0), 1: (1, 0), 2: (2, 0), 3: (3, 0)}
d = DS(N); owner = {}; links = []; steps = [gstep([graph(N, [], pos=P, lab={i: ACC[i][0] for i in N}, name="accounts"), d.F()], check="accounts 0..3 are separate", en="Label = name.", hi="Label = naam.", title="init")]
for i, a in enumerate(ACC):
    for m in a[1:]:
        if m in owner:
            j = owner[m]; d.unite(i, j); links.append([j, i])
            steps.append(gstep([graph(N, links, pos=P, hl=[i, j], pe=[(j, i)], lab={k: ACC[k][0] for k in N}, name="accounts"), d.F(hl=[i, j])], arrays=[lst([f"{k.split('@')[0]}→{v}" for k, v in owner.items()], "email → first account")], check=f"account {i}: {m} already belongs to account {j} → union({i}, {j})", en="Shared email = same person.", hi="Common email = same insaan.", title=f"union {j},{i}"))
        else:
            owner[m] = i
    steps.append(gstep([graph(N, links, pos=P, hl=[i], lab={k: ACC[k][0] for k in N}, name="accounts"), d.F()], arrays=[lst([f"{k.split('@')[0]}→{v}" for k, v in owner.items()], "email → first account")], check=f"account {i} done", en="New emails mapped to this account.", hi="Naye emails is account pe map.", title=f"account {i}"))
grp = {}
for m, i in owner.items(): grp.setdefault(d.find(i), []).append(m)
res = [[ACC[r][0]] + sorted(ms) for r, ms in grp.items()]
steps.append(gstep([graph(N, links, pos=P, ok=N, lab={k: ACC[k][0] for k in N}, name="accounts"), d.F()], arrays=[lst([" ".join(x.split("@")[0] for x in r[1:]) for r in res], "merged (emails)")], vars={"people": len(res)}, final=True, en="Root 0 gets 3 emails; Mary and the second John stay alone.", hi="Root 0 ko 3 emails; Mary aur doosra John akele."))
DRY = {"optimal": {"input": "4 accounts (John, John, Mary, John)", "steps": steps}}
