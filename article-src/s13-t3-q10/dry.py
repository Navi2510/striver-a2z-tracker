import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to, ser

PRE = [9, 15, 7, 20, 3]; IN = [9, 3, 15, 20, 7]; KIND = "post"
class N2:
    def __init__(s, v): s.val = v; s.left = None; s.right = None
root = [None]; steps = []
def B_(ps, pe, is_, ie, attach):
    if ps > pe: return None
    rv = PRE[ps] if KIND == "pre" else PRE[pe]
    n = N2(rv); attach(n); k = IN.index(rv); L = k - is_
    cur = ser(root[0])
    steps.append(card(cur, hl=rv, arrays=[arr(PRE, "postorder", hl=[ps if KIND == "pre" else pe], ok=list(range(ps, pe + 1))), arr(IN, "inorder", hl=[k], ok=list(range(is_, ie + 1)))], vars={"root": rv, "k": k, "leftSize": L}, check=f"root {rv}; inorder left part {IN[is_:k]}, right part {IN[k + 1:ie + 1]}", en="Green = current range.", hi="Green = current range.", title=f"root {rv}"))
    if KIND == "pre":
        B_(ps + 1, ps + L, is_, k - 1, lambda c: setattr(n, "left", c)); B_(ps + L + 1, pe, k + 1, ie, lambda c: setattr(n, "right", c))
    else:
        B_(ps, ps + L - 1, is_, k - 1, lambda c: setattr(n, "left", c)); B_(ps + L, pe - 1, k + 1, ie, lambda c: setattr(n, "right", c))
    return n
B_(0, 4, 0, 4, lambda c: root.__setitem__(0, c))
steps.append(card(ser(root[0]), ok=[3, 9, 20, 15, 7], vars={"answer": str(ser(root[0])).replace("None", "null")}, final=True, en="Tree rebuilt.", hi="Tree ban gaya."))
DRY = {"brute": {"input": "inorder = [9, 3, 15, 20, 7], postorder = [9, 15, 7, 20, 3]", "steps": steps}, "optimal": {"input": "inorder = [9, 3, 15, 20, 7], postorder = [9, 15, 7, 20, 3]", "steps": steps}}
