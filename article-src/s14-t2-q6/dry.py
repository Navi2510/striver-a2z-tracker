import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to, ser

V = [8, 3, 10, 1, 6, None, 14, None, None, 4, 7, 13]; root = build(V)

V2 = [5, 4, 6, None, None, 3, 7]; r2 = build(V2); steps = []; okv = []
def C(n, lo, hi):
    if not n: return True
    good = lo < n.val < hi
    if good: okv.append(n.val)
    steps.append(card(V2, hl=n.val, ok=list(okv), lab={n.val: f"({'−∞' if lo == float('-inf') else lo}, {'+∞' if hi == float('inf') else hi})"}, check=f"{n.val} in ({lo}, {hi})? " + ("yes" if good else "NO → false"), en="Label = allowed range.", hi="Label = allowed range.", title=f"node {n.val}"))
    if not good: return False
    return C(n.left, lo, n.val) and C(n.right, n.val, hi)
r = C(r2, float("-inf"), float("inf"))
steps.append(card(V2, ok=okv, hl=3, vars={"answer": str(r).lower()}, final=True, en="3 broke the range (5, 6).", hi="3 ne range (5, 6) todi."))
b = [card(V2, hl=5, vars={"max(left)": 4, "min(right)": 3}, check="min of right subtree = 3 ≤ 5 → false", en="Subtree extremes catch it too, but cost O(n) each.", hi="Subtree extremes bhi pakadte, par har baar O(n).", title="node 5"), card(V2, vars={"answer": "false"}, final=True, en="Not a BST.", hi="BST nahi.")]
DRY = {"brute": {"input": "root = [5, 4, 6, null, null, 3, 7]", "steps": b}, "optimal": {"input": "root = [5, 4, 6, null, null, 3, 7]", "steps": steps}}
