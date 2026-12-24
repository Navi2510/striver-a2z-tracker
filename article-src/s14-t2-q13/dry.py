import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to, ser

V = [8, 3, 10, 1, 6, None, 14, None, None, 4, 7, 13]; root = build(V)

V = [10, 5, 15, 1, 8, None, 7]; root = build(V); lab = {}; steps = []; best = [0]; good = []; bad = []
INF = float("inf")
def S(n):
    if not n: return (INF, -INF, 0)
    l = S(n.left); r = S(n.right)
    if l[2] != -1 and r[2] != -1 and l[1] < n.val < r[0]:
        sz = l[2] + r[2] + 1; best[0] = max(best[0], sz); res = (min(l[0], n.val), max(r[1], n.val), sz); good.append(n.val)
        lab[n.val] = f"[{res[0]},{res[1]}] s{sz}"; m = f"left max {l[1] if l[1] != -INF else '−∞'} < {n.val} < right min {r[0] if r[0] != INF else '+∞'} → BST of size {sz}"
    else:
        res = (0, 0, -1); bad.append(n.val); lab[n.val] = "✗"; m = f"{n.val}: " + ("a child is not a BST" if l[2] == -1 or r[2] == -1 else f"range broken (left max {l[1]}, right min {r[0]})") + " → not a BST"
    steps.append(card(V, hl=n.val, ok=good, dim=bad, lab=dict(lab), vars={"best": best[0]}, check=m, en="Label = [min,max] size.", hi="Label = [min,max] size.", title=f"node {n.val}"))
    return res
S(root)
steps.append(card(V, ok=good, dim=bad, lab=lab, vars={"answer": best[0]}, final=True, en="Subtree of 5.", hi="5 ka subtree."))
b = [card(V, hl=10, check="whole tree a BST? 7 is right of 15 but < 15 → no", en="Validate at the root.", hi="Root pe validate.", title="node 10"),
     card(V, hl=5, ok=[5, 1, 8], check="subtree of 5 is a BST → size 3", en="Left child.", hi="Left child.", title="node 5"),
     card(V, hl=15, check="subtree of 15 not a BST → try 7 → size 1", en="Right child.", hi="Right child.", title="node 15"),
     card(V, ok=[5, 1, 8], vars={"answer": 3}, final=True, en="max(3, 1) = 3.", hi="max(3, 1) = 3.")]
DRY = {"brute": {"input": "root = [10, 5, 15, 1, 8, null, 7]", "steps": b}, "optimal": {"input": "root = [10, 5, 15, 1, 8, null, 7]", "steps": steps}}
