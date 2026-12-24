import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to

V = [1, 2, 3, 4, 5, None, 6]; root = build(V)
st = [root]; res = []; steps = [card(V, hl=1, arrays=[lst([1], "stack")], check="push root", en="Start.", hi="Shuru.", title="init")]
while st:
    n = st.pop(); res.append(n.val); pushed = []
    if n.right: st.append(n.right); pushed.append(n.right.val)
    if n.left: st.append(n.left); pushed.append(n.left.val)
    steps.append(card(V, hl=n.val, ok=res, arrays=[lst([x.val for x in st], "stack", hl=[len(st) - 1] if st else None), lst(res, "res", ok=list(range(len(res))))],
                      check=f"pop {n.val}, write it" + (", push " + " then ".join(map(str, pushed)) if pushed else ""), en="Left ends up on top.", hi="Left top pe aata.", title=f"pop {n.val}"))
steps.append(card(V, ok=res, vars={"answer": str(res)}, final=True, en="Preorder.", hi="Preorder."))
DRY = {"optimal": {"input": "root = [1, 2, 3, 4, 5, null, 6]", "steps": steps}}
