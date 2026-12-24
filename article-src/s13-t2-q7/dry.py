import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to

V = [1, 2, 3, 4, 5, 6, 7, None, None, 8, 9]; root = build(V)
leaf = lambda n: not n.left and not n.right
res = []; steps = []
res.append(1); steps.append(card(V, hl=1, ok=res, arrays=[lst(res, "res", ok=list(range(len(res))))], check="root 1 is not a leaf → add", en="Part 0: root.", hi="Part 0: root.", title="root"))
cur = root.left
while cur:
    if not leaf(cur): res.append(cur.val); m = f"{cur.val} not a leaf → add"
    else: m = f"{cur.val} is a leaf → skip (comes later)"
    steps.append(card(V, hl=cur.val, ok=res, arrays=[lst(res, "res", ok=list(range(len(res))))], check=m, en="Part 1: left edge, top-down.", hi="Part 1: left edge, upar se neeche.", title=f"left edge {cur.val}"))
    cur = cur.left or cur.right
lv = []
def L(n):
    if leaf(n): lv.append(n.val); return
    if n.left: L(n.left)
    if n.right: L(n.right)
L(root)
for x in lv:
    res.append(x); steps.append(card(V, hl=x, ok=res, arrays=[lst(res, "res", ok=list(range(len(res))))], check=f"leaf {x} → add", en="Part 2: leaves left to right.", hi="Part 2: leaves left se right.", title=f"leaf {x}"))
tmp = []; cur = root.right
while cur:
    if not leaf(cur): tmp.append(cur.val)
    steps.append(card(V, hl=cur.val, ok=res, arrays=[lst(res, "res"), lst(tmp, "tmp")], check=(f"{cur.val} not a leaf → tmp" if not leaf(cur) else f"{cur.val} leaf → skip"), en="Part 3: right edge (collect).", hi="Part 3: right edge (collect).", title=f"right edge {cur.val}"))
    cur = cur.right or cur.left
res += tmp[::-1]
steps.append(card(V, ok=res, arrays=[lst(res, "res", ok=list(range(len(res))))], vars={"answer": str(res)}, final=True, en="tmp added reversed.", hi="tmp ulta add."))
DRY = {"optimal": {"input": "root = [1, 2, 3, 4, 5, 6, 7, null, null, 8, 9]", "steps": steps}}
