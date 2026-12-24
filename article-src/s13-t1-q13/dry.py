import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to

V = [1, 2, 3, 4, 5, None, 6]; root = build(V)
st = [(root, 1)]; pre = []; ino = []; post = []; steps = []
def S(): return [lst([f"({n.val},{s})" for n, s in st], "stack", hl=[len(st) - 1] if st else None), lst(pre, "pre"), lst(ino, "in"), lst(post, "post", ok=list(range(len(post))))]
while st:
    n, s = st.pop()
    if s == 1:
        pre.append(n.val); st.append((n, 2))
        if n.left: st.append((n.left, 1))
        m = f"({n.val},1): pre += {n.val}, push ({n.val},2)" + (f", ({n.left.val},1)" if n.left else "")
    elif s == 2:
        ino.append(n.val); st.append((n, 3))
        if n.right: st.append((n.right, 1))
        m = f"({n.val},2): in += {n.val}, push ({n.val},3)" + (f", ({n.right.val},1)" if n.right else "")
    else:
        post.append(n.val); m = f"({n.val},3): post += {n.val}"
    steps.append(card(V, hl=n.val, ok=post, lab={n.val: f"state {s}"}, arrays=S(), check=m, en="Which visit decides which list.", hi="Kaunsi mulakaat → kaunsi list.", title=f"({n.val}, {s})"))
steps.append(card(V, ok=post, vars={"pre": str(pre), "in": str(ino), "post": str(post)}, final=True, en="All three.", hi="Teeno."))
DRY = {"optimal": {"input": "root = [1, 2, 3, 4, 5, null, 6]", "steps": steps}}
