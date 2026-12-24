import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to

V = [1, 2, 3, 4, None, None, None, 5]; root = build(V)
res = []; seen = []; steps = []
def D(n, lv):
    if not n: return
    seen.append(n.val); add = lv == len(res)
    if add: res.append(n.val)
    steps.append(card(V, hl=n.val, ok=res, arrays=[lst(res, "res", ok=list(range(len(res))))], vars={"level": lv, "res.size": len(res) - (1 if add else 0)}, check=(f"level {lv} == size → first on this level → add {n.val}" if add else f"level {lv} already has {res[lv]} → skip"), en="Right subtree is visited first.", hi="Right subtree pehle.", title=f"node {n.val}"))
    D(n.right, lv + 1); D(n.left, lv + 1)
D(root, 0)
steps.append(card(V, hl=res, vars={"answer": str(res)}, final=True, en="Right view.", hi="Right view."))
from collections import deque
q = deque([root]); b = []; r2 = []
while q:
    s = len(q); lvl = []
    for i in range(s):
        n = q.popleft(); lvl.append(n.val)
        for c in (n.left, n.right):
            if c: q.append(c)
    r2.append(lvl[-1]); b.append(card(V, hl=lvl, ok=r2, arrays=[lst(lvl, "level"), lst(r2, "res")], check=f"last of {lvl} = {lvl[-1]}", en="Take the last.", hi="Aakhri lo.", title=f"level {len(r2) - 1}"))
b.append(card(V, hl=r2, vars={"answer": str(r2)}, final=True, en="Same.", hi="Same."))
DRY = {"brute": {"input": "root = [1, 2, 3, 4, null, null, null, 5]", "steps": b}, "optimal": {"input": "root = [1, 2, 3, 4, null, null, null, 5]", "steps": steps}}
