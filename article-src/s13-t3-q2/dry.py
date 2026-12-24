import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to, ser

V = [3, 5, 1, 6, 2, 0, 8, None, None, 7, 4]; root = build(V); P, Qn = 6, 4
lab = {}; steps = []; done = []
def L(n):
    if not n: return None
    if n.val in (P, Qn):
        lab[n.val] = f"↑{n.val}"; done.append(n.val)
        steps.append(card(V, hl=n.val, ok=done, lab=dict(lab), check=f"{n.val} is p or q → return {n.val}", en="Found one target.", hi="Ek target mila.", title=f"node {n.val}")); return n.val
    l = L(n.left); r = L(n.right)
    if l and r: ret = n.val; m = f"left gave {l}, right gave {r} → {n.val} is the LCA"
    else: ret = l or r; m = f"left {l}, right {r} → pass up {ret}"
    lab[n.val] = f"↑{ret}"; done.append(n.val)
    steps.append(card(V, hl=n.val, ok=done, lab=dict(lab), check=m, en="Label = what this node returns.", hi="Label = node kya return karta.", title=f"node {n.val}"))
    return ret
ans = L(root)
steps.append(card(V, hl=ans, ok=[P, Qn], lab=lab, vars={"answer": ans}, final=True, en="Root passed 5 up.", hi="Root ne 5 upar diya."))
b = [card(V, hl=[3, 5, 6], pe=[5, 6], arrays=[lst([3, 5, 6], "path to 6")], en="Path to p.", hi="p tak path.", title="path p"),
     card(V, hl=[3, 5, 2, 4], pe=[5, 2, 4], arrays=[lst([3, 5, 2, 4], "path to 4")], en="Path to q.", hi="q tak path.", title="path q"),
     card(V, hl=5, arrays=[lst([3, 5], "common prefix", ok=[0, 1])], check="last common = 5", en="Compare.", hi="Compare.", title="compare"),
     card(V, hl=5, vars={"answer": 5}, final=True, en="5.", hi="5.")]
DRY = {"brute": {"input": "root = [3, 5, 1, 6, 2, 0, 8, null, null, 7, 4], p = 6, q = 4", "steps": b}, "optimal": {"input": "root = [3, 5, 1, 6, 2, 0, 8, null, null, 7, 4], p = 6, q = 4", "steps": steps}}
