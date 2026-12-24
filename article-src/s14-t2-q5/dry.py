import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to, ser

V = [8, 3, 10, 1, 6, None, 14, None, None, 4, 7, 13]; root = build(V)

K = 3; cnt = [0]; ans = [None]; steps = []; seen = []
def I(n):
    if not n or ans[0] is not None: return
    I(n.left)
    if ans[0] is not None: return
    cnt[0] += 1; seen.append(n.val)
    hit = cnt[0] == K
    steps.append(card(V, hl=n.val, ok=seen, lab={n.val: f"#{cnt[0]}"}, arrays=[lst(seen, "visited (sorted)", ok=list(range(len(seen))))], vars={"count": cnt[0]}, check=(f"count {cnt[0]} == k → answer {n.val}, stop" if hit else f"count {cnt[0]} < {K}"), en="Inorder = increasing order.", hi="Inorder = badhta order.", title=f"visit {n.val}"))
    if hit: ans[0] = n.val; return
    I(n.right)
I(root)
steps.append(card(V, hl=ans[0], ok=seen, vars={"answer": ans[0]}, final=True, en="Stopped after 3 visits.", hi="3 visits ke baad ruk gaye."))
b = [card(V, ok=[1, 3, 4, 6, 7, 8, 10, 13, 14], arrays=[arr([1, 3, 4, 6, 7, 8, 10, 13, 14], "inorder", hl=[2])], check="index k − 1 = 2 → 4", en="Whole list first.", hi="Pehle poori list.", title="inorder"), card(V, hl=4, vars={"answer": 4}, final=True, en="4.", hi="4.")]
DRY = {"brute": {"input": "root = example BST, k = 3", "steps": b}, "optimal": {"input": "root = example BST, k = 3", "steps": steps}}
