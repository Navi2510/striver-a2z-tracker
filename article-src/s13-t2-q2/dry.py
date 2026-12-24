import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to

V = [1, 2, 3, 4, 5, None, None, 6]; root = build(V)
lab = {}; done = []; steps = []
def C(n):
    if not n: return 0
    lh = C(n.left)
    if lh == -1: return -1
    rh = C(n.right)
    if rh == -1: return -1
    bad = abs(lh - rh) > 1; h = -1 if bad else 1 + max(lh, rh); lab[n.val] = "✗ -1" if bad else f"h={h}"; done.append(n.val)
    steps.append(card(V, hl=n.val, ok=done if not bad else done[:-1], lab=dict(lab), vars={"lh": lh, "rh": rh, "return": h}, check=(f"|{lh} − {rh}| = {abs(lh - rh)} > 1 → -1" if bad else f"|{lh} − {rh}| ≤ 1 → height {h}"), en="Checked while returning.", hi="Return karte waqt check.", title=f"node {n.val}"))
    return h
r = C(root)
steps.append(card(V, ok=[x for x in done if x != 1], lab=lab, vars={"answer": str(r != -1).lower()}, final=True, en="Root returned -1 → not balanced.", hi="Root ne -1 diya → balanced nahi."))
def h(n): return 0 if not n else 1 + max(h(n.left), h(n.right))
b = [card(V, hl=1, lab={1: f"{h(root.left)} vs {h(root.right)}"}, vars={"lh": h(root.left), "rh": h(root.right)}, check="height(2) = 3, height(3) = 1 → |3 − 1| = 2 > 1", en="Each height is computed from scratch.", hi="Har height shuru se.", title="node 1"),
     card(V, vars={"answer": "false"}, final=True, en="Fails at the root.", hi="Root pe fail.")]
DRY = {"brute": {"input": "root = [1, 2, 3, 4, 5, null, null, 6]", "steps": b}, "optimal": {"input": "root = [1, 2, 3, 4, 5, null, null, 6]", "steps": steps}}
