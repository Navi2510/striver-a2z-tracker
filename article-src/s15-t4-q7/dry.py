from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
G = dict(nodes=[0, 1, 2, 3], edges=[[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]], pos={0: (0, 1), 1: (1, 0), 2: (1, 2), 3: (2, 1)}, directed=True)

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

s1, d = bford(G, 0, 2, copy=True)
s1.append(gcard(G, hl=3, lab=DL(d), vars={"answer": d[3]}, final=True, en="k + 1 = 2 rounds → at most 2 flights.", hi="k + 1 = 2 rounds → max 2 flights."))
adj = WADJ(G); cost = {u: None for u in G["nodes"]}; cost[0] = 0; q = deque([(0, 0, 0)]); par = {}
s2 = [gcard(G, hl=0, lab=DL(cost), arrays=[lst(["(0,0,0)"], "queue (stops,node,cost)")], check="cost[0] = 0, queue = [(0 stops, node 0, 0)]", en="Label = cheapest cost found.", hi="Label = sabse sasta cost.", title="init")]
while q:
    st, u, c = q.popleft()
    if st > 1:
        s2.append(gcard(G, hl=u, lab=DL(cost), pe=[(par[x], x) for x in par], arrays=[lst([f"({a},{b},{e})" for a, b, e in q] or ["∅"], "queue (stops,node,cost)")], check=f"pop ({st},{u},{c}): stops {st} > k = 1 → skip", en="Too many stops.", hi="Bahut stops.", title=f"pop {u}")); continue
    msg = []
    for v, p in adj[u]:
        if cost[v] is None or c + p < cost[v]: cost[v] = c + p; par[v] = u; q.append((st + 1, v, c + p)); msg.append(f"{v}: {c}+{p} = {c + p} ✓")
        else: msg.append(f"{v}: {c}+{p} = {c + p} ≥ {cost[v]} ✗")
    s2.append(gcard(G, hl=u, lab=DL(cost), pe=[(par[x], x) for x in par], arrays=[lst([f"({a},{b},{e})" for a, b, e in q] or ["∅"], "queue (stops,node,cost)")], check=f"pop ({st},{u},{c}) → " + "; ".join(msg), en="Pushed entries carry stops + 1.", hi="Push entries me stops + 1.", title=f"pop {u}"))
s2.append(gcard(G, hl=3, lab=DL(cost), vars={"answer": cost[3]}, final=True, en="0 → 1 → 3 = 700.", hi="0 → 1 → 3 = 700."))
DRY = {"brute": {"input": "src 0, dst 3, k = 1", "steps": s1}, "optimal": {"input": "src 0, dst 3, k = 1", "steps": s2}}
