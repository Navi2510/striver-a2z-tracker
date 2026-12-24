import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to

V = [1, 2, 3, 4, 5, None, 6, None, None, 7]; root = build(V)
lab = {}; done = []; steps = []
def H(n):
    if not n: return 0
    steps.append(card(V, hl=n.val, ok=done, lab=dict(lab), check=f"height({n.val}) → ask children", en="Go down first.", hi="Pehle neeche jao.", title=f"enter {n.val}"))
    lh = H(n.left); rh = H(n.right); h = 1 + max(lh, rh); lab[n.val] = f"h={h}"; done.append(n.val)
    steps.append(card(V, hl=n.val, ok=done, lab=dict(lab), vars={"lh": lh, "rh": rh, "return": h}, check=f"1 + max({lh}, {rh}) = {h}", en="Return the height to the parent.", hi="Height parent ko do.", title=f"return {n.val}"))
    return h
ans = H(root)
steps.append(card(V, ok=done, lab=lab, vars={"answer": ans}, final=True, en="Root height = 4.", hi="Root ki height = 4."))
from collections import deque
q = deque([root]); lv = 0; b = []; seen = []
while q:
    cur = [x.val for x in q]
    for _ in range(len(q)):
        n = q.popleft(); seen.append(n.val)
        for c in (n.left, n.right):
            if c: q.append(c)
    lv += 1
    b.append(card(V, hl=cur, ok=seen, arrays=[lst([x.val for x in q], "queue")], vars={"levels": lv}, check=f"level {lv}: {cur}", en="One level done → +1.", hi="Ek level → +1.", title=f"level {lv}"))
b.append(card(V, ok=seen, vars={"answer": lv}, final=True, en="4 levels.", hi="4 levels."))
DRY = {"brute": {"input": "root = [1, 2, 3, 4, 5, null, 6, null, null, 7]", "steps": b}, "optimal": {"input": "root = [1, 2, 3, 4, 5, null, 6, null, null, 7]", "steps": steps}}
