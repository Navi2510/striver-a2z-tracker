import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to

V = [1, 2, 3, 4, 5, None, 6]; root = build(V)
st = []; res = []; node = root; steps = []
while True:
    if node:
        st.append(node)
        steps.append(card(V, hl=node.val, ok=res, ptr={"node": node.val}, arrays=[lst([x.val for x in st], "stack", hl=[len(st) - 1]), lst(res, "res", ok=list(range(len(res))))], check=f"push {node.val}, go left", en="Keep going left.", hi="Left jaate raho.", title=f"push {node.val}"))
        node = node.left
    else:
        if not st: break
        node = st.pop(); res.append(node.val)
        steps.append(card(V, hl=node.val, ok=res, ptr={"node": node.val}, arrays=[lst([x.val for x in st], "stack", hl=[len(st) - 1] if st else None), lst(res, "res", ok=list(range(len(res))))], check=f"no more left → pop {node.val}, write it, go right", en="Left side finished.", hi="Left side khatam.", title=f"pop {node.val}"))
        node = node.right
steps.append(card(V, ok=res, vars={"answer": str(res)}, final=True, en="Inorder.", hi="Inorder."))
DRY = {"optimal": {"input": "root = [1, 2, 3, 4, 5, null, 6]", "steps": steps}}
