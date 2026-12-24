import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to, ser

V = [1, 2, 3, 4, 5, 6, 7, None, None, 8, 9]; root = build(V); X = 9
path = []; steps = []; dead = []
def D(n):
    if not n: return False
    path.append(n.val)
    steps.append(card(V, hl=n.val, ok=list(path), dim=list(dead), arrays=[lst(path, "path", ok=list(range(len(path))))], check=f"enter {n.val} → path {path}", en="Add on the way down.", hi="Neeche jaate add.", title=f"enter {n.val}"))
    if n.val == X:
        steps.append(card(V, hl=n.val, ok=list(path), dim=list(dead), arrays=[lst(path, "path", ok=list(range(len(path))))], check=f"{n.val} == x → found, return true", en="Stop here.", hi="Yahin ruko.", title="found")); return True
    if D(n.left) or D(n.right): return True
    path.pop(); dead.append(n.val)
    steps.append(card(V, hl=n.val, ok=list(path), dim=list(dead), arrays=[lst(path, "path")], check=f"x not below {n.val} → remove it (backtrack)", en="Dead end.", hi="Dead end.", title=f"back from {n.val}"))
    return False
D(root)
steps.append(card(V, ok=path, dim=dead, pe=path[1:], vars={"answer": str(path)}, final=True, en="Path root → x.", hi="Root → x raasta."))
from collections import deque
q = deque([root]); par = {1: None}; b = []
while q:
    n = q.popleft()
    for c in (n.left, n.right):
        if c: par[c.val] = n.val; q.append(c)
b.append(card(V, lab={k: f"p={v}" for k, v in par.items() if v is not None}, check="BFS: parent of every node", en="Label = parent.", hi="Label = parent.", title="parents"))
up = []; c = X
while c is not None:
    up.append(c); b.append(card(V, hl=c, ok=up, arrays=[lst(up, "climb")], check=f"at {c}, parent {par[c]}", en="Climb to the root.", hi="Root tak chadho.", title=f"at {c}")); c = par[c]
b.append(card(V, ok=up, vars={"answer": str(up[::-1])}, final=True, en="Reverse the climb.", hi="Chadhai ulti."))
DRY = {"brute": {"input": "root = [1, 2, 3, 4, 5, 6, 7, null, null, 8, 9], x = 9", "steps": b}, "optimal": {"input": "root = [1, 2, 3, 4, 5, 6, 7, null, null, 8, 9], x = 9", "steps": steps}}
