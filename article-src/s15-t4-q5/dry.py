from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque

INF = None
def MAT(rows, name=None, hl=(), ok=()):
    m = {"vals": [list(r) for r in rows]}
    if name: m["name"] = name
    if hl: m["hl"] = [list(x) for x in hl]
    if ok: m["ok"] = [list(x) for x in ok]
    return {"grid": m}
def WADJ(G):
    a = {u: [] for u in G["nodes"]}
    for e in G["edges"]:
        u, v, w = e
        a[u].append((v, w))
        if not G.get("directed"): a[v].append((u, w))
    return a
def DL(dist): return {u: ("∞" if d is None else str(d)) for u, d in dist.items()}
def HP(pq): return lst([f"({d},{u})" for d, u in sorted(pq)] or ["∅"], "min-heap (dist, node)")
def dijk(G, s, mode="pq"):
    adj = WADJ(G); dist = {u: None for u in G["nodes"]}; dist[s] = 0; pq = [(0, s)]; done = []; par = {}
    A = lambda: [HP(pq)] if mode == "pq" else [lst([("∞" if dist[u] is None else dist[u]) for u in G["nodes"]], "dist"), lst(done or ["∅"], "final")]
    steps = [gcard(G, hl=s, lab=DL(dist), arrays=A(), check=f"dist[{s}] = 0, every other node ∞", en="Label = best distance found so far.", hi="Label = ab tak ki best doori.", title="init")]
    while True:
        if mode == "pq":
            if not pq: break
            pq.sort(); d, u = pq.pop(0)
            if d > dist[u]:
                steps.append(gcard(G, hl=u, ok=done, lab=DL(dist), pe=[(par[x], x) for x in par], arrays=A(), check=f"pop ({d},{u}) but dist[{u}] = {dist[u]} < {d} → old entry, skip", en="A better entry was already used.", hi="Isse behtar entry pehle hi use ho chuki.", title="stale")); continue
        else:
            c = [x for x in G["nodes"] if x not in done and dist[x] is not None]
            if not c: break
            u = min(c, key=lambda x: dist[x]); d = dist[u]
        done.append(u); msg = []
        for v, w in adj[u]:
            if v in done and mode != "pq": continue
            if dist[v] is None or d + w < dist[v]:
                msg.append(f"{v}: {d}+{w} = {d + w} < {'∞' if dist[v] is None else dist[v]} ✓"); dist[v] = d + w; par[v] = u
                if mode == "pq": pq.append((d + w, v))
            else: msg.append(f"{v}: {d}+{w} = {d + w} ≥ {dist[v]} ✗")
        steps.append(gcard(G, hl=u, ok=done[:-1], lab=DL(dist), pe=[(par[x], x) for x in par], arrays=A(),
            check=(f"pop ({d},{u})" if mode == "pq" else f"smallest unfinished dist = {d} at node {u}") + " → relax " + ("; ".join(msg) or "nothing"),
            en="Bold edges = current shortest-path tree.", hi="Bold edges = abhi ka shortest-path tree.", title=f"take {u}"))
    return steps, dist
def bford(G, s, rounds, copy=False, INFV="∞"):
    dist = {u: None for u in G["nodes"]}; dist[s] = 0; steps = [gcard(G, hl=s, lab=DL(dist), check=f"dist[{s}] = 0, others ∞; relax every edge {rounds} time(s)", en="Label = dist.", hi="Label = dist.", title="init")]
    for r in range(1, rounds + 1):
        prev = dict(dist) if copy else dist; ch = []; msg = []
        for u, v, w in G["edges"]:
            src = prev[u]
            if src is not None and (dist[v] is None or src + w < dist[v]):
                msg.append(f"{u}→{v}: {src}{'+' if w >= 0 else ''}{w} = {src + w}"); dist[v] = src + w; ch.append((u, v))
        steps.append(gcard(G, hl=[v for _, v in ch], lab=DL(dist), pe=ch, check=f"round {r}: " + ("; ".join(msg) if msg else "nothing changed"), en="Highlighted edges improved a distance this round." + (" (using last round's values)" if copy else ""), hi="Highlighted edges ne is round doori ghatayi." + (" (pichhle round ki values se)" if copy else ""), title=f"round {r}"))
    return steps, dist

g = [[0, 0, 0], [1, 1, 0], [1, 1, 0]]; n = 3
D = [["█" if g[r][c] else "·" for c in range(n)] for r in range(n)]
D[0][0] = 1; q = deque([(0, 0)]); seen = [(0, 0)]
steps = [grid(D, hl=[(0, 0)], arrays=[lst(["(0,0)"], "queue")], check="start (0,0) open → dist 1", en="Grid shows dist (· = unseen, █ = blocked).", hi="Grid me dist (· = unseen, █ = band).", title="init")]
while q:
    r, c = q.popleft()
    if (r, c) == (n - 1, n - 1):
        steps.append(grid(D, hl=[(r, c)], ok=seen, vars={"answer": D[r][c]}, final=True, en="Reached the end.", hi="End mil gaya.")); break
    new = []
    for a in (-1, 0, 1):
        for b in (-1, 0, 1):
            x, y = r + a, c + b
            if 0 <= x < n and 0 <= y < n and g[x][y] == 0 and (x, y) not in seen: D[x][y] = D[r][c] + 1; seen.append((x, y)); q.append((x, y)); new.append((x, y))
    steps.append(grid(D, hl=[(r, c)], ok=[s for s in seen if s != (r, c)], arrays=[lst([f"({x},{y})" for x, y in q] or ["∅"], "queue")], check=f"pop ({r},{c}) dist {D[r][c]} → new open neighbours {new} get {D[r][c] + 1}" if new else f"pop ({r},{c}) → nothing new", en="8 directions checked.", hi="8 directions check.", title=f"pop ({r},{c})"))
DRY = {"optimal": {"input": "grid = [[0,0,0],[1,1,0],[1,1,0]]", "steps": steps}}
