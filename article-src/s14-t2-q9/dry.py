import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to, ser

V = [8, 3, 10, 1, 6, None, 14, None, None, 4, 7, 13]; root = build(V)

K = 6; steps = []; n = root; succ = -1; p = []
while n:
    p.append(n.val)
    if n.val > K: succ = n.val; m = f"{n.val} > {K} → succ = {n.val}, go left"; nx = n.left
    else: m = f"{n.val} ≤ {K} → go right"; nx = n.right
    steps.append(card(V, hl=n.val, ok=p[:-1], pe=p[1:], vars={"succ": succ}, check=m, en="Successor walk.", hi="Successor walk.", title=f"succ at {n.val}")); n = nx
n = root; pred = -1; q = []
while n:
    q.append(n.val)
    if n.val < K: pred = n.val; m = f"{n.val} < {K} → pred = {n.val}, go right"; nx = n.right
    else: m = f"{n.val} ≥ {K} → go left"; nx = n.left
    steps.append(card(V, hl=n.val, ok=q[:-1], pe=q[1:], vars={"pred": pred, "succ": succ}, check=m, en="Predecessor walk.", hi="Predecessor walk.", title=f"pred at {n.val}")); n = nx
steps.append(card(V, hl=[pred, succ], vars={"answer": f"[{pred}, {succ}]"}, final=True, en="Neighbours of 6.", hi="6 ke padosi."))
b = [card(V, arrays=[arr([1, 3, 4, 6, 7, 8, 10, 13, 14], "inorder", hl=[2, 4])], check="neighbours of 6 → 4 and 7", en="Sorted list.", hi="Sorted list.", title="inorder"), card(V, hl=[4, 7], vars={"answer": "[4, 7]"}, final=True, en="Same.", hi="Same.")]
DRY = {"brute": {"input": "root = example BST, key = 6", "steps": b}, "optimal": {"input": "root = example BST, key = 6", "steps": steps}}
