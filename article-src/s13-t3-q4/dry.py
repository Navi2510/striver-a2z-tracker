import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to, ser

V = [10, 8, 2, 3, 5, 2]; root = build(V); steps = []; okv = []
def C(n):
    if not n: return True
    if not n.left and not n.right:
        okv.append(n.i); steps.append(card(V, hl=[n.i], ok=list(okv), by="idx", check=f"{n.val} is a leaf → ok", en="Leaves pass.", hi="Leaves pass.", title=f"leaf {n.val}")); return True
    s = (n.left.val if n.left else 0) + (n.right.val if n.right else 0); good = s == n.val
    if good: okv.append(n.i)
    steps.append(card(V, hl=[n.i], ok=list(okv), by="idx", vars={"children sum": s}, check=f"{n.val} {'==' if good else '!='} {s}", en="Compare with the children.", hi="Children se compare.", title=f"node {n.val}"))
    return good and C(n.left) and C(n.right)
r = C(root)
steps.append(card(V, ok=okv, by="idx", vars={"answer": str(r).lower()}, final=True, en="Every node passed.", hi="Har node pass."))
DRY = {"optimal": {"input": "root = [10, 8, 2, 3, 5, 2]", "steps": steps}}
