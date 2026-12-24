import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to

V = [1, 2, 3, 4, 5, 6, 7]; root = build(V)
from collections import deque
q = deque([(root, 0, 0)]); mp = {}; seen = []; lab = {}; steps = []
while q:
    n, r, c = q.popleft(); mp.setdefault(c, {}).setdefault(r, []).append(n.val); mp[c][r].sort(); seen.append(n.val); lab[n.val] = f"({r},{c})"
    for ch, dc in ((n.left, -1), (n.right, 1)):
        if ch: q.append((ch, r + 1, c + dc))
    view = [f"{k}:" + "/".join(",".join(map(str, mp[k][rr])) for rr in sorted(mp[k])) for k in sorted(mp)]
    steps.append(card(V, hl=n.val, ok=seen, lab=dict(lab), arrays=[lst([f"{x.val}" for x, _, _ in q], "queue"), lst(view, "map col:rows")], check=f"node {n.val} → row {r}, col {c}", en="Label = (row, col).", hi="Label = (row, col).", title=f"node {n.val}"))
res = [[v for rr in sorted(mp[k]) for v in mp[k][rr]] for k in sorted(mp)]
steps.append(card(V, ok=seen, lab=lab, vars={"answer": str(res)}, final=True, en="Columns left to right.", hi="Columns left se right."))
b = [card(V, lab={k: v for k, v in [(1, "(0,0)"), (2, "(1,-1)"), (3, "(1,1)"), (4, "(2,-2)"), (5, "(2,0)"), (6, "(2,0)"), (7, "(2,2)")]}, arrays=[lst(["(-2,2,4)", "(-1,1,2)", "(0,0,1)", "(0,2,5)", "(0,2,6)", "(1,1,3)", "(2,2,7)"], "sorted (col,row,val)")], check="collect and sort", en="Triples sorted.", hi="Triples sorted.", title="sort"),
     card(V, vars={"answer": str(res)}, final=True, en="Cut where the column changes.", hi="Column badle wahan kaato.")]
DRY = {"brute": {"input": "root = [1, 2, 3, 4, 5, 6, 7]", "steps": b}, "optimal": {"input": "root = [1, 2, 3, 4, 5, 6, 7]", "steps": steps}}
