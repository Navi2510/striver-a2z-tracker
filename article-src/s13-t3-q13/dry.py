import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to, ser

V = [1, 2, 3, 4, 5, None, 6]; root = build(V); PRE = False
res = []; steps = []; threads = {}
cur = root
def LAB(): return {k: f"→{v}" for k, v in threads.items()}
while cur:
    if not cur.left:
        res.append(cur.val)
        steps.append(card(V, hl=cur.val, ok=res, ptr={"cur": cur.val}, lab=LAB(), arrays=[lst(res, "res", ok=list(range(len(res))))], check=f"{cur.val} has no left → write it, go right", en="Labels = temporary threads.", hi="Labels = temporary threads.", title=f"cur {cur.val}"))
        cur = cur.right
        if cur is None and False: pass
        continue
    prev = cur.left
    while prev.right and prev.right is not cur: prev = prev.right
    if prev.right is None:
        prev.right = cur; threads[prev.val] = cur.val
        if PRE: res.append(cur.val)
        steps.append(card(V, hl=cur.val, ok=res, ptr={"cur": cur.val, "prev": prev.val}, lab=LAB(), arrays=[lst(res, "res", ok=list(range(len(res))))], check=f"first visit: thread {prev.val} → {cur.val}" + (f", write {cur.val}" if PRE else "") + ", go left", en="Make a way back, then go left.", hi="Wapas aane ka raasta, phir left.", title=f"thread {prev.val}→{cur.val}"))
        cur = cur.left
    else:
        prev.right = None; threads.pop(prev.val, None)
        if not PRE: res.append(cur.val)
        steps.append(card(V, hl=cur.val, ok=res, ptr={"cur": cur.val, "prev": prev.val}, lab=LAB(), arrays=[lst(res, "res", ok=list(range(len(res))))], check=f"thread found at {prev.val} → left side done, remove it" + ("" if PRE else f", write {cur.val}") + ", go right", en="Back through the thread.", hi="Thread se wapas.", title=f"back at {cur.val}"))
        cur = cur.right
steps.append(card(V, ok=res, vars={"answer": str(res)}, final=True, en="No stack, no recursion; tree restored.", hi="Na stack, na recursion; tree wapas jaisa."))
st = [root]; b = []; r2 = []

st = []; node = root
while node or st:
    if node: st.append(node); node = node.left
    else:
        node = st.pop(); r2.append(node.val)
        b.append(card(V, hl=node.val, ok=r2, arrays=[lst([x.val for x in st], "stack"), lst(r2, "res")], check=f"pop {node.val}", en="O(h) stack.", hi="O(h) stack.", title=f"pop {node.val}"))
        node = node.right
b.append(card(V, ok=r2, vars={"answer": str(r2)}, final=True, en="Uses a stack.", hi="Stack use."))
DRY = {"brute": {"input": "root = [1, 2, 3, 4, 5, null, 6]", "steps": b}, "optimal": {"input": "root = [1, 2, 3, 4, 5, null, 6]", "steps": steps}}
