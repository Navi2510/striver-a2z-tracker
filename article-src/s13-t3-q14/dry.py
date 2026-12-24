import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to, ser

V = [1, 2, 5, 3, 4, None, 6]
def run(kind):
    root = build(V); steps = []
    if kind == "opt":
        cur = root
        while cur:
            if cur.left:
                prev = cur.left
                while prev.right: prev = prev.right
                steps.append(card(ser(root), hl=[cur.val, prev.val], ptr={"cur": cur.val, "prev": prev.val}, check=f"cur {cur.val} has left; rightmost of left = {prev.val}", en="Find the left subtree's last preorder node.", hi="Left subtree ka aakhri preorder node.", title=f"at {cur.val}"))
                prev.right = cur.right; cur.right = cur.left; cur.left = None
                steps.append(card(ser(root), hl=cur.val, ptr={"cur": cur.val}, check=f"{prev.val}.right = old right; left subtree moved to the right of {cur.val}", en="Tree after rewiring.", hi="Rewire ke baad tree.", title=f"rewire {cur.val}"))
            cur = cur.right
    elif kind == "bet":
        prev = [None]
        def F(n):
            if not n: return
            F(n.right); F(n.left)
            n.right = prev[0]; n.left = None; prev[0] = n
            steps.append(card(ser(root), hl=n.val, check=f"{n.val}.right = {n.right.val if n.right else 'null'}, left = null → prev = {n.val}", en="List grows from the back.", hi="List peeche se badhti.", title=f"node {n.val}"))
        F(root)
    else:
        L = []
        def P(n):
            if n: L.append(n); P(n.left); P(n.right)
        P(root)
        steps.append(card(V, arrays=[lst([x.val for x in L], "preorder list")], check="collect nodes in preorder", en="Step 1.", hi="Step 1.", title="collect"))
        for a, b in zip(L, L[1:]): a.left = None; a.right = b
        L[-1].left = None
        steps.append(card(ser(root), check="link list[i].right = list[i + 1]", en="Step 2.", hi="Step 2.", title="link"))
    steps.append(card(ser(root), ok=[1, 2, 3, 4, 5, 6], vars={"answer": str(ser(root)).replace("None", "null")}, final=True, en="Right chain in preorder.", hi="Preorder me right chain."))
    return steps
DRY = {"brute": {"input": "root = [1, 2, 5, 3, 4, null, 6]", "steps": run("bru")}, "better": {"input": "root = [1, 2, 5, 3, 4, null, 6]", "steps": run("bet")}, "optimal": {"input": "root = [1, 2, 5, 3, 4, null, 6]", "steps": run("opt")}}
