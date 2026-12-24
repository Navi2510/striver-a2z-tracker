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

arr = [2, 5, 7]; start, end = 3, 30
nodes = [3]; edges = []; pos = {3: (0, 1)}; dist = {3: 0}; q = deque([3])
G = lambda: dict(nodes=list(nodes), edges=[list(e) for e in edges], pos=dict(pos), directed=True)
steps = [gcard(G(), hl=3, lab={3: "0"}, arrays=[lst([3], "queue")], check="start = 3, dist 0", en="Nodes appear as we discover them; label = steps.", hi="Nodes discover hote dikhte; label = steps.", title="init")]
col = {1: 0}; ans = None
while q and ans is None:
    x = q.popleft(); msg = []
    for a in arr:
        y = x * a % 100000
        if y not in dist:
            dist[y] = dist[x] + 1; nodes.append(y); edges.append([x, y, f"×{a}"]); lv = dist[y]; pos[y] = (lv, col.get(lv, 0)); col[lv] = col.get(lv, 0) + 1
            msg.append(f"×{a} → {y} (step {dist[y]})")
            if y == end: ans = dist[y]; break
            q.append(y)
        else: msg.append(f"×{a} → {y} already seen")
    steps.append(gcard(G(), hl=x, ok=[n for n in nodes if n != x], lab={n: str(dist[n]) for n in nodes}, arrays=[lst(list(q) or ["∅"], "queue")], check=f"pop {x} → " + "; ".join(msg), en="Edge label = the multiplier used.", hi="Edge label = kis se multiply.", title=f"pop {x}"))
steps.append(gcard(G(), hl=end, ok=nodes, lab={n: str(dist[n]) for n in nodes}, vars={"answer": ans}, final=True, en="3 → 6 → 30.", hi="3 → 6 → 30."))
DRY = {"optimal": {"input": "arr = [2, 5, 7], start = 3, end = 30", "steps": steps}}
