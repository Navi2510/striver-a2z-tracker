import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to, ser

V = [8, 3, 10, 1, 6, None, 14, None, None, 4, 7, 13]; root = build(V)

PRE = [8, 5, 1, 7, 10, 12]
class N2:
    def __init__(s, v): s.val = v; s.left = None; s.right = None
st = {"i": 0}; holder = [None]; steps = []
def Bd(bound, attach):
    i = st["i"]
    if i == len(PRE) or PRE[i] > bound:
        if i < len(PRE): steps.append(card(ser(holder[0]), arrays=[arr(PRE, "preorder", hl=[i])], vars={"bound": "∞" if bound == float("inf") else bound}, check=f"{PRE[i]} > bound {bound} → null, subtree ends".replace("inf", "∞"), en="Value belongs higher up.", hi="Value upar ki hai.", title=f"{PRE[i]} vs {bound}"))
        return None
    n = N2(PRE[i]); st["i"] += 1; attach(n)
    steps.append(card(ser(holder[0]), hl=n.val, arrays=[arr(PRE, "preorder", ok=list(range(st["i"])), hl=[i])], vars={"bound": "∞" if bound == float("inf") else bound}, check=f"{n.val} < bound {bound} → new node".replace("inf", "∞"), en="Left gets bound = node value.", hi="Left ko bound = node value.", title=f"place {n.val}"))
    Bd(n.val, lambda c: setattr(n, "left", c)); Bd(bound, lambda c: setattr(n, "right", c))
    return n
Bd(float("inf"), lambda c: holder.__setitem__(0, c))
steps.append(card(ser(holder[0]), ok=PRE, vars={"answer": str(ser(holder[0])).replace("None", "null")}, final=True, en="Each value placed once.", hi="Har value ek baar."))
holder2 = [N2(PRE[0])]; b = [card([8], hl=8, check="root 8", en="Start.", hi="Start.", title="root")]
for v in PRE[1:]:
    c = holder2[0]
    while True:
        if v < c.val:
            if c.left is None: c.left = N2(v); break
            c = c.left
        else:
            if c.right is None: c.right = N2(v); break
            c = c.right
    b.append(card(ser(holder2[0]), hl=v, check=f"insert {v}", en="Normal BST insert.", hi="Normal BST insert.", title=f"insert {v}"))
b.append(card(ser(holder2[0]), vars={"answer": str(ser(holder2[0])).replace("None", "null")}, final=True, en="Same tree.", hi="Wahi tree."))
bt = [card([8, 5, 10, 1, 7, None, 12], arrays=[arr(PRE, "preorder"), arr(sorted(PRE), "inorder = sorted")], check="sort a copy → inorder", en="BST inorder is sorted.", hi="BST inorder sorted.", title="sort"),
      card([8, 5, 10, 1, 7, None, 12], hl=8, arrays=[arr(sorted(PRE), "inorder", hl=[3])], check="root 8 at inorder index 3 → left {1, 5, 7}, right {10, 12}", en="Then the usual pre + in build.", hi="Phir normal pre + in build.", title="split"),
      card([8, 5, 10, 1, 7, None, 12], vars={"answer": "[8, 5, 10, 1, 7, null, 12]"}, final=True, en="Same tree.", hi="Wahi tree.")]
DRY = {"brute": {"input": "preorder = [8, 5, 1, 7, 10, 12]", "steps": b}, "better": {"input": "preorder = [8, 5, 1, 7, 10, 12]", "steps": bt}, "optimal": {"input": "preorder = [8, 5, 1, 7, 10, 12]", "steps": steps}}
