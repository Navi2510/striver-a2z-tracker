import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to

V = [-10, 9, 20, None, None, 15, 7]; root = build(V)
lab = {}; done = []; steps = []; best = [float("-inf")]
def D(n):
    if not n: return 0
    l = max(0, D(n.left)); r = max(0, D(n.right)); old = best[0]; best[0] = max(best[0], n.val + l + r); ret = n.val + max(l, r)
    lab[n.val] = f"↑{ret}"; done.append(n.val)
    steps.append(card(V, hl=n.val, ok=done, lab=dict(lab), vars={"l": l, "r": r, "val+l+r": n.val + l + r, "best": best[0], "return": ret}, changed=["best"] if best[0] != old else None,
                      check=f"bend: {n.val} + {l} + {r} = {n.val + l + r}; up: {n.val} + max({l}, {r}) = {ret}", en="Label = sum handed to the parent.", hi="Label = parent ko diya sum.", title=f"node {n.val}"))
    return ret
D(root)
steps.append(card(V, ok=done, lab=lab, vars={"answer": best[0]}, final=True, en="42 = 15 + 20 + 7.", hi="42 = 15 + 20 + 7.", pe=[15, 7]))
b = [card(V, hl=-10, vars={"here": "-10 + 9 + 35 = 34"}, check="down(9) = 9, down(20) = 20 + 15 = 35", en="Bend at the root.", hi="Root pe mod.", title="X = -10"),
     card(V, hl=20, vars={"here": "20 + 15 + 7 = 42"}, check="down(15) = 15, down(7) = 7", en="Bend at 20.", hi="20 pe mod.", title="X = 20"),
     card(V, vars={"answer": 42}, final=True, en="Max over all X.", hi="Saare X ka max.")]
DRY = {"brute": {"input": "root = [-10, 9, 20, null, null, 15, 7]", "steps": b}, "optimal": {"input": "root = [-10, 9, 20, null, null, 15, 7]", "steps": steps}}
