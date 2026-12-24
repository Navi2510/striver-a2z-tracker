from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
OPS = [[0, 0], [0, 0], [1, 1], [1, 0], [0, 1], [0, 3], [1, 3], [0, 4], [3, 2], [2, 2], [1, 2], [0, 2]]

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

n, m = 4, 5
def show(g): return [[("■" if g[r][c] else "·") for c in range(m)] for r in range(n)]
g = [[0] * m for _ in range(n)]; res = []; s1 = []
def count():
    seen = set(); c = 0
    for i in range(n):
        for j in range(m):
            if g[i][j] and (i, j) not in seen:
                c += 1; st = [(i, j)]; seen.add((i, j))
                while st:
                    a, b = st.pop()
                    for x, y in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                        if 0 <= x < n and 0 <= y < m and g[x][y] and (x, y) not in seen: seen.add((x, y)); st.append((x, y))
    return c
for r, c in OPS[:6]:
    g[r][c] = 1; k = count(); res.append(k)
    s1.append(grid(show(g), hl=[(r, c)], arrays=[lst(res, "answers")], check=f"land ({r},{c}) → scan whole grid → {k} island(s)", en="Every operation rescans all n·m cells.", hi="Har operation saare n·m cells dobara scan.", title=f"op ({r},{c})"))
s1.append(grid(show(g), arrays=[lst(res, "answers")], vars={"note": "…same for the remaining 6 ops"}, final=True, en="Correct but O(n·m) per operation.", hi="Sahi par har operation O(n·m)."))
land = [[False] * m for _ in range(n)]; P = list(range(n * m))
def find(x):
    while P[x] != x: P[x] = P[P[x]]; x = P[x]
    return x
cnt = 0; res = []; s2 = []
for r, c in OPS:
    if land[r][c]:
        res.append(cnt); s2.append(grid(show(land), hl=[(r, c)], arrays=[lst(res, "answers")], vars={"cnt": cnt}, check=f"({r},{c}) already land → cnt stays {cnt}", en="Repeat operation.", hi="Repeat operation.", title=f"op ({r},{c})")); continue
    land[r][c] = True; cnt += 1; msg = [f"new land → cnt {cnt}"]; nb = []
    for x, y in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
        if 0 <= x < n and 0 <= y < m and land[x][y]:
            a, b = find(r * m + c), find(x * m + y); nb.append((x, y))
            if a != b: P[a] = b; cnt -= 1; msg.append(f"merge with ({x},{y}) → {cnt}")
            else: msg.append(f"({x},{y}) same island")
    res.append(cnt)
    s2.append(grid(show(land), hl=[(r, c)], ok=nb, arrays=[lst(res, "answers")], vars={"cnt": cnt}, check=f"({r},{c}): " + "; ".join(msg), en="Green = land neighbours checked.", hi="Green = check kiye land padosi.", title=f"op ({r},{c})"))
s2.append(grid(show(land), arrays=[lst(res, "answers")], vars={"answer": str(res)}, final=True, en="No rescans needed.", hi="Dobara scan nahi."))
DRY = {"brute": {"input": "n = 4, m = 5, 12 operations", "steps": s1}, "optimal": {"input": "n = 4, m = 5, 12 operations", "steps": s2}}
