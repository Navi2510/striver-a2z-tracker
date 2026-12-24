import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to

V = [1, 2, 3, 4, 5, None, 6]; root = build(V)
st = []; res = []; cur = root; last = None; steps = []
def S(): return [lst([x.val for x in st], "stack", hl=[len(st) - 1] if st else None), lst(res, "res", ok=list(range(len(res))))]
while cur or st:
    if cur:
        st.append(cur); steps.append(card(V, hl=cur.val, ok=res, arrays=S(), vars={"last": last.val if last else "null"}, check=f"push {cur.val}, go left", en="Go left.", hi="Left jao.", title=f"push {cur.val}")); cur = cur.left
    else:
        top = st[-1]
        if top.right and top.right is not last:
            cur = top.right; steps.append(card(V, hl=top.val, ok=res, arrays=S(), vars={"last": last.val if last else "null"}, check=f"top {top.val}: right {top.right.val} not done → go right", en="First visit from the left.", hi="Left se pehli mulakaat.", title=f"peek {top.val}"))
        else:
            res.append(top.val); last = st.pop()
            steps.append(card(V, hl=top.val, ok=res, arrays=S(), vars={"last": last.val}, check=f"top {top.val}: right done (or none) → write {top.val}", en="Both sides finished.", hi="Dono side khatam.", title=f"write {top.val}"))
steps.append(card(V, ok=res, vars={"answer": str(res)}, final=True, en="Postorder.", hi="Postorder."))
DRY = {"optimal": {"input": "root = [1, 2, 3, 4, 5, null, 6]", "steps": steps}}
