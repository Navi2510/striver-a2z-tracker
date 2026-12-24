import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to, ser

V = [8, 3, 10, 1, 6, None, 14, None, None, 4, 7, 13]; root = build(V)

steps = []; p = []; n = root
while n:
    p.append(n.val); steps.append(card(V, hl=n.val, ok=p[:-1], pe=p[1:], check=(f"{n.val} has a left child → go left" if n.left else f"{n.val} has no left → min = {n.val}"), en="Min: keep going left.", hi="Min: left jaate raho.", title=f"min at {n.val}")); n = n.left
q = []; n = root
while n:
    q.append(n.val); steps.append(card(V, hl=n.val, ok=p + q[:-1], pe=p[1:] + q[1:], check=(f"{n.val} has a right child → go right" if n.right else f"{n.val} has no right → max = {n.val}"), en="Max: keep going right.", hi="Max: right jaate raho.", title=f"max at {n.val}")); n = n.right
steps.append(card(V, hl=[1, 14], vars={"answer": "[1, 14]"}, final=True, en="Two short walks.", hi="Do chhote walks."))
b = [card(V, ok=[8, 3, 1, 6, 4, 7, 10, 14, 13], vars={"min": 1, "max": 14}, check="visit all 9 nodes", en="Running min / max.", hi="Running min / max.", title="DFS"), card(V, hl=[1, 14], vars={"answer": "[1, 14]"}, final=True, en="Same.", hi="Same.")]
DRY = {"brute": {"input": "root = example BST", "steps": b}, "optimal": {"input": "root = example BST", "steps": steps}}
