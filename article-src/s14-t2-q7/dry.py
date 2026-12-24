import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to, ser

V = [8, 3, 10, 1, 6, None, 14, None, None, 4, 7, 13]; root = build(V)

P, Qv = 4, 7; n = root; steps = []; p = []
while n:
    p.append(n.val)
    if P < n.val and Qv < n.val: m = f"{P}, {Qv} < {n.val} → go left"; nx = n.left
    elif P > n.val and Qv > n.val: m = f"{P}, {Qv} > {n.val} → go right"; nx = n.right
    else: m = f"{P} and {Qv} split at {n.val} → LCA"; nx = None
    steps.append(card(V, hl=n.val, ok=[P, Qv] + p[:-1], pe=p[1:], check=m, en="p and q are green.", hi="p aur q green.", title=f"at {n.val}"))
    if nx is None: break
    n = nx
steps.append(card(V, hl=n.val, ok=[P, Qv], vars={"answer": n.val}, final=True, en="6.", hi="6."))
b = [card(V, hl=[4, 7], check="run the general recursive LCA (visits 8, 3, 1, 6, 4, 7, …)", en="Works on any binary tree.", hi="Kisi bhi binary tree pe.", title="general LCA"), card(V, hl=6, vars={"answer": 6}, final=True, en="Same answer.", hi="Same answer.")]
DRY = {"brute": {"input": "root = example BST, p = 4, q = 7", "steps": b}, "optimal": {"input": "root = example BST, p = 4, q = 7", "steps": steps}}
