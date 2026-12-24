import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to, ser

V = [1, 2, 3, 4, 5, 6]; root = build(V); steps = []; lab = {}; done = []
def C(n):
    if not n: return 0
    lh = 0; x = n
    while x: lh += 1; x = x.left
    rh = 0; x = n
    while x: rh += 1; x = x.right
    if lh == rh:
        c = (1 << lh) - 1; lab[n.val] = f"={c}"
        steps.append(card(V, hl=n.val, ok=done, lab=dict(lab), vars={"lh": lh, "rh": rh, "count": c}, check=f"lh {lh} == rh {rh} → perfect → 2^{lh} − 1 = {c}", en="No need to look inside.", hi="Andar dekhna nahi.", title=f"node {n.val}"))
        done.append(n.val); return c
    steps.append(card(V, hl=n.val, ok=done, lab=dict(lab), vars={"lh": lh, "rh": rh}, check=f"lh {lh} ≠ rh {rh} → recurse", en="Split into children.", hi="Children me todo.", title=f"node {n.val}"))
    c = 1 + C(n.left) + C(n.right); lab[n.val] = f"={c}"; done.append(n.val)
    steps.append(card(V, hl=n.val, ok=done, lab=dict(lab), vars={"count": c}, check=f"1 + left + right = {c}", en="Combine.", hi="Jodo.", title=f"back at {n.val}"))
    return c
ans = C(root)
steps.append(card(V, ok=done, lab=lab, vars={"answer": ans}, final=True, en="6 nodes.", hi="6 nodes."))
b = [card(V, ok=[1, 2, 3, 4, 5, 6], check="visit all six", en="Plain counting.", hi="Seedhi ginti.", title="count"), card(V, vars={"answer": 6}, final=True, en="6.", hi="6.")]
DRY = {"brute": {"input": "root = [1, 2, 3, 4, 5, 6]", "steps": b}, "optimal": {"input": "root = [1, 2, 3, 4, 5, 6]", "steps": steps}}
