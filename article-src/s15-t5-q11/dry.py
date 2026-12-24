from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
SW = [[0, 1, 2, 3, 4], [24, 23, 22, 21, 5], [12, 13, 14, 15, 16], [11, 17, 18, 19, 20], [10, 9, 8, 7, 6]]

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

g = SW; n = 5
def can(t):
    if g[0][0] > t: return False, []
    seen = [(0, 0)]; st = [(0, 0)]
    while st:
        r, c = st.pop()
        for x, y in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= x < n and 0 <= y < n and (x, y) not in seen and g[x][y] <= t: seen.append((x, y)); st.append((x, y))
    return (n - 1, n - 1) in seen, seen
lo, hi = 0, 24; s1 = []
while lo < hi:
    mid = (lo + hi) // 2; ok, seen = can(mid)
    s1.append(grid(g, ok=seen, hl=[(n - 1, n - 1)], vars={"lo": lo, "hi": hi, "mid": mid}, check=f"t = {mid}: cells ≤ {mid} reachable = {len(seen)} → " + ("target reached → hi = mid" if ok else "target not reached → lo = mid + 1"), en="Green = reachable at this water level.", hi="Green = is level pe pahunchne layak.", title=f"t = {mid}"))
    if ok: hi = mid
    else: lo = mid + 1
s1.append(grid(g, vars={"answer": lo}, final=True, en="Smallest working t.", hi="Sabse chhota chalne wala t."))
import heapq
pq = [(g[0][0], 0, 0)]; seen = {(0, 0)}; T = [["·"] * n for _ in range(n)]; T[0][0] = g[0][0]; popped = []; s2 = []
while pq:
    t, r, c = heapq.heappop(pq); popped.append((r, c))
    if (r, c) == (n - 1, n - 1):
        s2.append(grid(T, hl=[(r, c)], ok=popped[:-1], vars={"answer": t}, final=True, en="Target popped.", hi="Target pop.")); break
    new = []
    for x, y in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
        if 0 <= x < n and 0 <= y < n and (x, y) not in seen:
            seen.add((x, y)); nt = max(t, g[x][y]); T[x][y] = nt; heapq.heappush(pq, (nt, x, y)); new.append(f"({x},{y})→{nt}")
    if new or len(s2) < 30:
        s2.append(grid(T, hl=[(r, c)], ok=popped[:-1], arrays=[lst([f"{a}" for a, _, _ in sorted(pq)][:8] or ["∅"], "heap times (smallest 8)")], check=f"pop ({r},{c}) time {t}" + (" → push " + ", ".join(new) if new else ""), en="Grid = time needed to reach each seen cell.", hi="Grid = har seen cell tak ka time.", title=f"pop ({r},{c})"))
DRY = {"brute": {"input": "5×5 spiral grid", "steps": s1}, "optimal": {"input": "5×5 spiral grid", "steps": s2}}
