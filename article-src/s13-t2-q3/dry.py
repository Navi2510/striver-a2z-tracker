import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to

V = [1, 2, 3, 4, 5, None, None, 6, None, None, 7, 8, None, None, 9]; root = build(V)
lab = {}; done = []; steps = []; best = [0]
def H(n):
    if not n: return 0
    lh = H(n.left); rh = H(n.right); old = best[0]; best[0] = max(best[0], lh + rh); h = 1 + max(lh, rh)
    lab[n.val] = f"h={h}"; done.append(n.val)
    steps.append(card(V, hl=n.val, ok=done, lab=dict(lab), vars={"lh": lh, "rh": rh, "lh+rh": lh + rh, "best": best[0]}, changed=["best"] if best[0] != old else None, check=f"bend at {n.val}: {lh} + {rh} = {lh + rh}" + (" → new best" if best[0] != old else ""), en="Height to parent, path length to best.", hi="Height parent ko, raasta best ko.", title=f"node {n.val}"))
    return h
H(root)
steps.append(card(V, ok=done, lab=lab, vars={"answer": best[0]}, final=True, en="Best bend at node 2.", hi="Best mod node 2 pe.", pe=[6, 4, 5, 7, 8, 9]))
def h(n): return 0 if not n else 1 + max(h(n.left), h(n.right))
b = []
for v, n in ((1, root), (2, root.left)):
    b.append(card(V, hl=v, vars={"height(left)": h(n.left), "height(right)": h(n.right), "through": h(n.left) + h(n.right)}, check=f"bend at {v} → {h(n.left) + h(n.right)}", en="Heights recomputed from scratch.", hi="Heights shuru se.", title=f"node {v}"))
b.append(card(V, vars={"answer": 6}, final=True, en="Max over all nodes = 6 (at 2).", hi="Saare nodes ka max = 6 (2 pe)."))
DRY = {"brute": {"input": "root = [1, 2, 3, 4, 5, null, null, 6, null, null, 7, 8, null, null, 9]", "steps": b}, "optimal": {"input": "root = [1, 2, 3, 4, 5, null, null, 6, null, null, 7, 8, null, null, 9]", "steps": steps}}
