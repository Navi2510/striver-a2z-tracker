import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to, ser

V = [8, 3, 10, 1, 6, None, 14, None, None, 4, 7, 13]; root = build(V)

V = [8, 3, 10, 1, 13, None, 14, None, None, 4, 7, 6]; root = build(V)
st = {"prev": None, "first": None, "middle": None, "last": None}; steps = []; seen = []
def I(n):
    if not n: return
    I(n.left)
    p = st["prev"]; seen.append(n.val); m = f"prev {p.val if p else '-'} → cur {n.val}"
    if p and p.val > n.val:
        if st["first"] is None: st["first"] = p; st["middle"] = n; m += " → DROP #1: first = " + str(p.val) + ", middle = " + str(n.val)
        else: st["last"] = n; m += " → DROP #2: last = " + str(n.val)
    st["prev"] = n
    marks = [x.val for x in (st["first"], st["middle"], st["last"]) if x]
    steps.append(card(V, hl=n.val, ok=[x for x in seen if x not in marks], arrays=[lst(seen, "inorder so far")], vars={"first": st["first"].val if st["first"] else "-", "middle": st["middle"].val if st["middle"] else "-", "last": st["last"].val if st["last"] else "-"}, check=m, en="Watching for prev > cur.", hi="prev > cur pe nazar.", title=f"visit {n.val}"))
    I(n.right)
I(root)
a = st["first"]; b2 = st["last"] or st["middle"]; a.val, b2.val = b2.val, a.val
NV = ser(root)
steps.append(card(NV, hl=[6, 13], vars={"swap": "13 ↔ 6", "answer": str(NV).replace("None", "null")}, final=True, en="Two drops → swap first and last.", hi="Do drops → first aur last swap."))
b = [card(V, arrays=[arr([1, 3, 4, 13, 7, 8, 10, 6, 14], "inorder"), arr([1, 3, 4, 6, 7, 8, 10, 13, 14], "sorted")], check="write sorted values back in inorder order", en="Overwrite.", hi="Overwrite.", title="sort"), card([8, 3, 10, 1, 6, None, 14, None, None, 4, 7, 13], hl=[6, 13], vars={"answer": "fixed"}, final=True, en="Fixed.", hi="Theek.")]
DRY = {"brute": {"input": "root = [8, 3, 10, 1, 13, null, 14, null, null, 4, 7, 6]", "steps": b}, "optimal": {"input": "root = [8, 3, 10, 1, 13, null, 14, null, null, 4, 7, 6]", "steps": steps}}
