import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to

V = [1, 2, 3, None, 4, None, None, None, 5, None, 6]; root = build(V)
from collections import deque
KIND = "bottom"
q = deque([(root, 0)]); mp = {}; seen = []; steps = []; lab = {}
while q:
    n, c = q.popleft(); seen.append(n.val); lab[n.val] = f"c{c}"
    if KIND == "top":
        new = c not in mp
        if new: mp[c] = n.val
        m = f"col {c} " + ("first time → keep " + str(n.val) if new else "already has " + str(mp[c]) + " → hidden")
    else:
        old = mp.get(c); mp[c] = n.val
        m = f"col {c} → overwrite with {n.val}" + (f" (was {old})" if old is not None else "")
    for ch, dc in ((n.left, -1), (n.right, 1)):
        if ch: q.append((ch, c + dc))
    steps.append(card(V, hl=n.val, ok=list(mp.values()), lab=dict(lab), arrays=[lst([f"{x.val}" for x, _ in q], "queue"), lst([f"{k}:{mp[k]}" for k in sorted(mp)], "map col:val")], check=m, en="BFS order = top to bottom.", hi="BFS order = upar se neeche.", title=f"node {n.val}"))
res = [mp[k] for k in sorted(mp)]
steps.append(card(V, hl=res, lab=lab, vars={"answer": str(res)}, final=True, en="Read the map by column.", hi="Map column se padho."))
def dfs_steps():
    mp2 = {}; out = []
    def D(n, d, c):
        if not n: return
        if KIND == "top":
            ok = c not in mp2 or d < mp2[c][0]
        else:
            ok = c not in mp2 or d >= mp2[c][0]
        if ok: mp2[c] = (d, n.val)
        out.append(card(V, hl=n.val, ok=[v for _, v in mp2.values()], arrays=[lst([f"{k}:{mp2[k][1]}(d{mp2[k][0]})" for k in sorted(mp2)], "map col:val(depth)")], check=f"node {n.val} depth {d} col {c} → " + ("keep" if ok else "skip"), en="DFS with depth.", hi="Depth ke saath DFS.", title=f"node {n.val}"))
        D(n.left, d + 1, c - 1); D(n.right, d + 1, c + 1)
    D(root, 0, 0)
    out.append(card(V, hl=[mp2[k][1] for k in sorted(mp2)], vars={"answer": str([mp2[k][1] for k in sorted(mp2)])}, final=True, en="Same answer.", hi="Same answer."))
    return out
DRY = {"brute": {"input": "root = [1, 2, 3, null, 4, null, null, null, 5, null, 6]", "steps": dfs_steps()}, "optimal": {"input": "root = [1, 2, 3, null, 4, null, null, null, 5, null, 6]", "steps": steps}}
