import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to, ser

V = [1, 2, 3, 4, 5, None, 6, None, None, 7, 8]; root = build(V); T0 = 8
par = {}
def M(n, p):
    if not n: return
    par[n.val] = p; M(n.left, n); M(n.right, n)
M(root, None)
def node(v, n=root):
    if not n: return None
    if n.val == v: return n
    return node(v, n.left) or node(v, n.right)
q = [node(T0)]; burnt = {T0}; t = 0; lab = {T0: "0"}
steps = [card(V, hl=T0, ok=[T0], lab=dict(lab), arrays=[lst([T0], "fire queue")], vars={"time": 0}, check="fire starts at 8", en="Second 0.", hi="Second 0.", title="start")]
while q:
    nq = []
    for n in q:
        for nb in (n.left, n.right, par[n.val]):
            if nb and nb.val not in burnt: burnt.add(nb.val); nq.append(nb); lab[nb.val] = str(t + 1)
    if nq:
        t += 1
        steps.append(card(V, hl=[x.val for x in nq], ok=list(burnt), lab=dict(lab), arrays=[lst([x.val for x in nq], "fire queue")], vars={"time": t}, check=f"second {t}: {[x.val for x in nq]} catch fire", en="Spread to left, right, parent.", hi="Left, right, parent tak.", title=f"second {t}"))
    q = nq
steps.append(card(V, ok=list(burnt), lab=lab, vars={"answer": t}, final=True, en="Last node (6) burns at second 5.", hi="Aakhri node (6) second 5 pe."))
DRY = {"optimal": {"input": "root = [1, 2, 3, 4, 5, null, 6, null, null, 7, 8], target = 8", "steps": steps}}
