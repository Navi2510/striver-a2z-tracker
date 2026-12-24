from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
G = dict(nodes=[0, 1, 2, 3, 4, 5], edges=[[0, 1, 2], [0, 4, 1], [4, 5, 4], [4, 2, 2], [1, 2, 3], [2, 3, 6], [5, 3, 1]], pos={0: (0, 1), 1: (1, 0), 4: (1, 2), 2: (2, 1), 5: (2, 2.6), 3: (3, 1.6)}, directed=True)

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

b, dd = bford(G, 0, 5)
b.append(gcard(G, ok=G["nodes"], lab=DL(dd), vars={"answer": str([dd[u] if dd[u] is not None else -1 for u in G["nodes"]])}, final=True, en="This edge order happened to finish in round 1 — the other rounds are wasted. A bad order needs all N − 1; topo order guarantees one pass.", hi="Is edge order me round 1 me hi ho gaya — baaki rounds bekaar. Bura order ho to N − 1 chahiye; topo order ek pass ki guarantee deta."))
adj = WADJ(G); vis = []; st = []
def T(u):
    vis.append(u)
    for v, w in adj[u]:
        if v not in vis: T(v)
    st.append(u)
for i in G["nodes"]:
    if i not in vis: T(i)
order = st[::-1]
s = [gcard(G, lab={u: f"#{i + 1}" for i, u in enumerate(order)}, arrays=[lst(order, "topo order")], check=f"topo order (DFS + stack) = {order}", en="Label = position in topo order.", hi="Label = topo order me position.", title="topo")]
dist = {u: None for u in G["nodes"]}; dist[0] = 0; par = {}; done = []
for u in order:
    done.append(u)
    if dist[u] is None:
        s.append(gcard(G, hl=u, ok=done[:-1], lab=DL(dist), arrays=[lst(order, "topo order", hl=[order.index(u)])], check=f"{u}: dist ∞ → skip", en="Unreachable.", hi="Unreachable.", title=f"node {u}")); continue
    msg = []
    for v, w in adj[u]:
        if dist[v] is None or dist[u] + w < dist[v]: msg.append(f"{v}: {dist[u]}+{w} = {dist[u] + w} ✓"); dist[v] = dist[u] + w; par[v] = u
        else: msg.append(f"{v}: {dist[u]}+{w} = {dist[u] + w} ≥ {dist[v]} ✗")
    s.append(gcard(G, hl=u, ok=done[:-1], lab=DL(dist), pe=[(par[x], x) for x in par], arrays=[lst(order, "topo order", hl=[order.index(u)])], check=f"dist[{u}] = {dist[u]} is final → relax " + ("; ".join(msg) or "no arrows"), en="Everything before u in the order is already done.", hi="Order me u se pehle sab ho chuka.", title=f"node {u}"))
res = [dist[u] if dist[u] is not None else -1 for u in G["nodes"]]
s.append(gcard(G, ok=G["nodes"], lab=DL(dist), pe=[(par[x], x) for x in par], vars={"answer": str(res)}, final=True, en="One pass.", hi="Ek pass."))
DRY = {"brute": {"input": "N = 6, edges = [[0,1,2],[0,4,1],[4,5,4],[4,2,2],[1,2,3],[2,3,6],[5,3,1]]", "steps": b}, "optimal": {"input": "N = 6, edges = [[0,1,2],[0,4,1],[4,5,4],[4,2,2],[1,2,3],[2,3,6],[5,3,1]]", "steps": s}}
