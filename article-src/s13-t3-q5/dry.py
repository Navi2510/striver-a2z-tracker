import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to, ser

V = [3, 5, 1, 6, 2, 0, 8, None, None, 7, 4]; root = build(V); T0 = 5; K = 2
par = {}
def M(n, p):
    if not n: return
    par[n.val] = p; M(n.left, n); M(n.right, n)
M(root, None)
def node(v, n=root):
    if not n: return None
    if n.val == v: return n
    return node(v, n.left) or node(v, n.right)
steps = [card(V, lab={k: f"p={v.val}" for k, v in par.items() if v}, check="mark every parent", en="Now we can move up too.", hi="Ab upar bhi ja sakte.", title="parents")]
t = node(T0); q = [t]; seen = {T0}; d = 0; lab = {T0: "0"}
steps.append(card(V, hl=T0, ok=list(seen), lab=dict(lab), arrays=[lst([T0], "queue")], vars={"dist": 0}, check="start at the target", en="Ring 0.", hi="Ring 0.", title="start"))
while q and d < K:
    nq = []
    for n in q:
        for nb in (n.left, n.right, par[n.val]):
            if nb and nb.val not in seen: seen.add(nb.val); nq.append(nb); lab[nb.val] = str(d + 1)
    q = nq; d += 1
    steps.append(card(V, hl=[x.val for x in q], ok=list(seen), lab=dict(lab), arrays=[lst([x.val for x in q], "queue")], vars={"dist": d}, check=f"ring {d}: {[x.val for x in q]}", en="Spread to left, right, parent.", hi="Left, right, parent tak failao.", title=f"ring {d}"))
steps.append(card(V, hl=[x.val for x in q], lab=lab, vars={"answer": str([x.val for x in q])}, final=True, en="Queue after k rings.", hi="k rings ke baad queue."))
DRY = {"optimal": {"input": "root = [3, 5, 1, 6, 2, 0, 8, null, null, 7, 4], target = 5, k = 2", "steps": steps}}
