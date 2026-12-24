from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
G = dict(nodes=['a', 'b', 'c', 'd'], edges=[['b', 'a'], ['d', 'a'], ['a', 'c'], ['b', 'd']], pos={'b': (0, 0), 'd': (1, 1), 'a': (0, 2), 'c': (1, 3)}, directed=True)

def ADJ(G):
    a = {u: [] for u in G["nodes"]}
    for e in G["edges"]: a[e[0]].append(e[1])
    return a
def kahn(G, what="topo"):
    adj = ADJ(G); ind = {u: 0 for u in G["nodes"]}
    for u in G["nodes"]:
        for v in adj[u]: ind[v] += 1
    q = deque(u for u in G["nodes"] if ind[u] == 0); order = []; gone = []
    L = lambda: {x: f"in {ind[x]}" for x in G["nodes"] if x not in order}
    steps = [gcard(G, hl=list(q), lab=L(), arrays=[lst(list(q), "queue"), lst(order, what)], check=f"indegree 0 (nothing must come before) → queue {list(q)}", en="Label = indegree = arrows coming in.", hi="Label = indegree = andar aate arrows.", title="indegree")]
    while q:
        u = q.popleft(); order.append(u); new = []
        for v in adj[u]:
            ind[v] -= 1; gone.append((u, v))
            if ind[v] == 0: q.append(v); new.append(v)
        steps.append(gcard(G, hl=u, ok=order[:-1], lab=L(), pe=[(u, v) for v in adj[u]], de=[e for e in gone if e[0] != u], arrays=[lst(list(q), "queue"), lst(order, what)],
            check=f"pop {u} → {what}; its arrows removed → " + (", ".join(f"{v}: in {ind[v]}" for v in adj[u]) or "no arrows") + (f"; new 0s {new} → queue" if new else ""),
            en="Removing u's arrows lowers the indegree of the nodes it points to.", hi="u ke arrows hatao → jinpe point karta unki indegree ghatti.", title=f"pop {u}"))
    return steps, order
def dfs_topo(G):
    adj = ADJ(G); vis = []; st = []; path = []; steps = []
    def D(u):
        vis.append(u); path.append(u)
        steps.append(gcard(G, hl=u, ok=[x for x in st], lab={x: "path" for x in path}, pe=list(zip(path, path[1:])), arrays=[lst(path, "dfs path"), lst(st[::-1], "stack (top first)")], check=f"enter {u}: go to unvisited arrows {[v for v in adj[u] if v not in vis]}", en="Label = on the current DFS path.", hi="Label = current DFS path pe.", title=f"dfs({u})"))
        for v in adj[u]:
            if v not in vis: D(v)
        path.pop(); st.append(u)
        steps.append(gcard(G, hl=u, ok=list(st), lab={x: "path" for x in path}, arrays=[lst(path, "dfs path"), lst(st[::-1], "stack (top first)")], check=f"{u} finished (everything after it is done) → push {u}", en="Pushed after all its descendants.", hi="Apne saare aage wale ke baad push.", title=f"push {u}"))
    for i in G["nodes"]:
        if i not in vis: D(i)
    return steps, st[::-1]
def dfs_states(G, keep=False):
    adj = ADJ(G); state = {u: 0 for u in G["nodes"]}; steps = []; st = []
    NM = {0: "new", 1: "path", 2: "done"}
    L = lambda: {x: NM[state[x]] for x in G["nodes"] if state[x]}
    def D(u):
        state[u] = 1
        steps.append(gcard(G, hl=u, ok=[x for x in G["nodes"] if state[x] == 2], lab=L(), arrays=[lst(st[::-1], "finish stack")], check=f"enter {u}: state = 1 (on path)", en="1 = on the current path, 2 = finished.", hi="1 = current path pe, 2 = khatam.", title=f"dfs({u})"))
        for v in adj[u]:
            if state[v] == 1:
                steps.append(gcard(G, hl=[u, v], lab=L(), pe=[(u, v)], arrays=[lst(st[::-1], "finish stack")], check=f"{u} → {v} and state[{v}] = 1 → CYCLE", en="Arrow back into the current path.", hi="Current path me wapas arrow.", title="cycle"))
                return False
            if state[v] == 0 and not D(v): return False
        state[u] = 2; st.append(u)
        steps.append(gcard(G, hl=u, ok=[x for x in G["nodes"] if state[x] == 2], lab=L(), arrays=[lst(st[::-1], "finish stack")], check=f"{u} finished → state 2, push", en="All arrows from here are cycle-free.", hi="Yahan se saare arrows cycle-free.", title=f"done {u}"))
        return True
    for i in G["nodes"]:
        if state[i] == 0 and not D(i):
            if not keep: return steps, False, state
    return steps, True, state

W = ["baa", "abcd", "abca", "cab", "cad"]; got = []; steps = []
for i in range(len(W) - 1):
    a, b = W[i], W[i + 1]
    for j in range(min(len(a), len(b))):
        if a[j] != b[j]:
            got.append((a[j], b[j]))
            steps.append(gcard(dict(G, edges=[list(e) for e in got]), hl=[a[j], b[j]], pe=[(a[j], b[j])], arrays=[lst([a, b], "pair"), lst([f"{x}→{y}" for x, y in got], "rules")], check=f"{a} vs {b}: first difference at position {j + 1}: {a[j]} ≠ {b[j]} → arrow {a[j]} → {b[j]}", en="Only the first different letter matters.", hi="Sirf pehla alag letter maayne rakhta.", title=f"pair {i + 1}"))
            break
ks, order = kahn(G, "alien order")
steps += ks
steps.append(gcard(G, ok=order, lab={u: f"#{i + 1}" for i, u in enumerate(order)}, arrays=[lst(order, "alien order")], vars={"answer": '"' + "".join(order) + '"'}, final=True, en="Every rule points forward.", hi="Har rule aage point karta."))
DRY = {"optimal": {"input": 'dict = ["baa","abcd","abca","cab","cad"], k = 4', "steps": steps}}
