from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
G = dict(nodes=[0, 1, 2, 3], edges=[[0, 1, 3], [1, 2, 1], [1, 3, 4], [2, 3, 1]], pos={0: (0, 0), 1: (1, 0), 2: (2, 1), 3: (1, 1.6)})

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

s1 = []; best = None; ans = None
for s in G["nodes"]:
    st, dist = dijk(G, s, "pq")
    cnt = sum(1 for j in G["nodes"] if j != s and dist[j] is not None and dist[j] <= 4)
    near = [j for j in G["nodes"] if j != s and dist[j] is not None and dist[j] <= 4]
    if best is None or cnt <= best: best = cnt; ans = s
    s1.append(gcard(G, hl=s, ok=near, lab=DL(dist), vars={"count": cnt, "best": best, "answer so far": ans}, check=f"Dijkstra from {s}: within 4 → {near} → count {cnt}" + (" ≤ best → answer = " + str(s) if ans == s else ""), en="Green = within the threshold.", hi="Green = threshold ke andar.", title=f"city {s}"))
s1.append(gcard(G, hl=ans, vars={"answer": ans}, final=True, en="0 and 3 both have 2; 3 is larger.", hi="0 aur 3 dono 2; 3 bada."))
n = 4; d = [["∞"] * n for _ in range(n)]
for i in range(n): d[i][i] = 0
for u, v, w in G["edges"]: d[u][v] = w; d[v][u] = w
s2 = [gcard(G, extra=[MAT(d, "dist")], check="direct roads only", en="Matrix = best distances so far.", hi="Matrix = ab tak best doori.", title="init")]
for k in range(n):
    ch = []
    for i in range(n):
        for j in range(n):
            if d[i][k] != "∞" and d[k][j] != "∞" and (d[i][j] == "∞" or d[i][k] + d[k][j] < d[i][j]): d[i][j] = d[i][k] + d[k][j]; ch.append((i, j))
    s2.append(gcard(G, hl=k, extra=[MAT(d, f"after k = {k}", hl=ch)], check=f"via {k}: {len(ch)} cell(s) improved", en=f"i → {k} → j tried for every pair.", hi=f"Har pair i → {k} → j.", title=f"k = {k}"))
cnts = [sum(1 for j in range(n) if j != i and d[i][j] != "∞" and d[i][j] <= 4) for i in range(n)]
ok = [(i, j) for i in range(n) for j in range(n) if i != j and d[i][j] != "∞" and d[i][j] <= 4]
s2.append(gcard(G, hl=3, extra=[MAT(d, "≤ 4 highlighted", hl=ok)], arrays=[lst(cnts, "count per city")], vars={"answer": 3}, final=True, en="Smallest count 2 at cities 0 and 3 → 3.", hi="Sabse kam 2, cities 0 aur 3 → 3."))
DRY = {"brute": {"input": "n = 4, threshold = 4", "steps": s1}, "optimal": {"input": "n = 4, threshold = 4", "steps": s2}}
