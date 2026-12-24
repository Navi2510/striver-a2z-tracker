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

g = [[1, 0, 1], [0, 0, 0], [0, 1, 1]]; n = 3
s1 = []; best = 0
for i in range(n):
    for j in range(n):
        if g[i][j]: continue
        g[i][j] = 1; seen = {(i, j)}; st = [(i, j)]
        while st:
            a, b = st.pop()
            for x, y in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                if 0 <= x < n and 0 <= y < n and g[x][y] and (x, y) not in seen: seen.add((x, y)); st.append((x, y))
        best = max(best, len(seen))
        s1.append(grid(g, hl=[(i, j)], ok=[s for s in seen if s != (i, j)], vars={"size": len(seen), "best": best}, check=f"flip ({i},{j}) → BFS island size {len(seen)}", en="Flip, measure, undo.", hi="Flip, naapo, wapas.", title=f"flip ({i},{j})"))
        g[i][j] = 0
s1.append(grid(g, vars={"answer": best}, final=True, en="Best flip gives 4.", hi="Best flip se 4."))
P = list(range(n * n)); S = [1] * (n * n)
def find(x):
    while P[x] != x: x = P[x]
    return x
for r in range(n):
    for c in range(n):
        if not g[r][c]: continue
        for x, y in ((r + 1, c), (r, c + 1)):
            if x < n and y < n and g[x][y]:
                a, b = find(r * n + c), find(x * n + y)
                if a != b:
                    if S[a] < S[b]: a, b = b, a
                    P[b] = a; S[a] += S[b]
names = {}; L = [["·"] * n for _ in range(n)]
for r in range(n):
    for c in range(n):
        if g[r][c]:
            rt = find(r * n + c); names.setdefault(rt, "ABCDEFG"[len(names)]); L[r][c] = f"{names[rt]}{S[rt]}"
s2 = [grid(L, check="label islands with DSU: " + ", ".join(f"{v} size {S[k]}" for k, v in names.items()), en="Cell text = island name + size.", hi="Cell text = island naam + size.", title="islands")]
best = 0
for r in range(n):
    for c in range(n):
        if g[r][c]: continue
        roots = []; nbs = []
        for x, y in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            if 0 <= x < n and 0 <= y < n and g[x][y]:
                nbs.append((x, y)); rt = find(x * n + y)
                if rt not in roots: roots.append(rt)
        tot = 1 + sum(S[k] for k in roots); best = max(best, tot)
        s2.append(grid(L, hl=[(r, c)], ok=nbs, vars={"total": tot, "best": best}, check=f"0 at ({r},{c}): neighbour islands {[names[k] for k in roots] or 'none'} → 1 + " + (" + ".join(str(S[k]) for k in roots) or "0") + f" = {tot}", en="Distinct islands only.", hi="Sirf alag islands.", title=f"try ({r},{c})"))
s2.append(grid(L, vars={"answer": best}, final=True, en="Flip (1,2): A1 + C2 + 1 = 4.", hi="(1,2) flip: A1 + C2 + 1 = 4."))
DRY = {"brute": {"input": "grid = [[1,0,1],[0,0,0],[0,1,1]]", "steps": s1}, "optimal": {"input": "grid = [[1,0,1],[0,0,0],[0,1,1]]", "steps": s2}}
