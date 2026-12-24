from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
G = dict(nodes=[0, 1, 2, 3, 4, 5, 6], edges=[[0, 6, 7], [0, 1, 2], [1, 2, 3], [1, 3, 3], [6, 3, 3], [3, 5, 1], [6, 5, 1], [2, 5, 1], [0, 4, 5], [4, 6, 2]], pos={0: (0, 1.5), 1: (1, 0), 4: (1, 3), 2: (2, 0), 3: (2, 1.5), 6: (2, 3), 5: (3, 1.5)})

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

adj = WADJ(G); dist = {u: None for u in G["nodes"]}; ways = {u: 0 for u in G["nodes"]}; dist[0] = 0; ways[0] = 1; pq = [(0, 0)]; done = []
L = lambda: {u: ("∞" if dist[u] is None else f"{dist[u]} · {ways[u]}w") for u in G["nodes"]}
steps = [gcard(G, hl=0, lab=L(), arrays=[HP(pq)], check="dist[0] = 0, ways[0] = 1", en="Label = dist · ways.", hi="Label = dist · ways.", title="init")]
while pq:
    pq.sort(); d, u = pq.pop(0)
    if d > dist[u]: continue
    done.append(u); msg = []
    for v, w in adj[u]:
        if dist[v] is None or d + w < dist[v]: dist[v] = d + w; ways[v] = ways[u]; pq.append((d + w, v)); msg.append(f"{v}: {d + w} shorter → ways = {ways[u]}")
        elif d + w == dist[v]: ways[v] += ways[u]; msg.append(f"{v}: {d + w} equal → ways += {ways[u]} = {ways[v]}")
    steps.append(gcard(G, hl=u, ok=done[:-1], lab=L(), arrays=[HP(pq)], check=f"pop ({d},{u}) → " + ("; ".join(msg) if msg else "nothing changes"), en="Shorter resets ways, equal adds.", hi="Chhota reset, barabar jodta.", title=f"pop {u}"))
steps.append(gcard(G, ok=G["nodes"], lab=L(), vars={"answer": ways[6]}, final=True, en="4 shortest routes to 6.", hi="6 tak 4 shortest raaste."))
DRY = {"optimal": {"input": "n = 7, 10 roads", "steps": steps}}
