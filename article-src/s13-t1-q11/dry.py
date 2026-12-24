import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to

V = [1, 2, 3, 4, 5, None, 6]; root = build(V)
s1 = [root]; s2 = []; steps = [card(V, hl=1, arrays=[lst([1], "st1"), lst([], "st2")], check="push root on st1", en="Start.", hi="Shuru.", title="init")]
while s1:
    n = s1.pop(); s2.append(n); p = []
    if n.left: s1.append(n.left); p.append(n.left.val)
    if n.right: s1.append(n.right); p.append(n.right.val)
    steps.append(card(V, hl=n.val, ok=[x.val for x in s2], arrays=[lst([x.val for x in s1], "st1", hl=[len(s1) - 1] if s1 else None), lst([x.val for x in s2], "st2", hl=[len(s2) - 1])],
                      check=f"pop {n.val} from st1 → push on st2" + (", push " + " then ".join(map(str, p)) + " on st1" if p else ""), en="st2 collects Root-Right-Left.", hi="st2 me Root-Right-Left.", title=f"move {n.val}"))
res = [x.val for x in reversed(s2)]
steps.append(card(V, ok=res, arrays=[lst(res, "res", ok=list(range(len(res))))], check="pop all of st2", en="Reverse gives postorder.", hi="Reverse = postorder.", title="empty st2"))
steps.append(card(V, ok=res, vars={"answer": str(res)}, final=True, en="Postorder.", hi="Postorder."))
DRY = {"optimal": {"input": "root = [1, 2, 3, 4, 5, null, 6]", "steps": steps}}
