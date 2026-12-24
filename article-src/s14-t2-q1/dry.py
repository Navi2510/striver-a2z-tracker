import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to, ser

V = [8, 3, 10, 1, 6, None, 14, None, None, 4, 7, 13]; root = build(V)

X = 5; CEIL = True; ans = -1; n = root; steps = []; p = []
while n:
    p.append(n.val)
    if n.val == X: steps.append(card(V, hl=n.val, ok=p[:-1], pe=p[1:], vars={"ans": X}, check="equal → answer", en="Exact match.", hi="Exact match.", title=f"at {n.val}")); ans = X; break
    if (n.val > X) == CEIL:
        ans = n.val; d = "left" if CEIL else "right"; m = f"{n.val} {'>' if CEIL else '<'} {X} → candidate {n.val}, try {d}"
    else:
        d = "right" if CEIL else "left"; m = f"{n.val} {'<' if CEIL else '>'} {X} → useless, go {d}"
    steps.append(card(V, hl=n.val, ok=p[:-1], pe=p[1:], vars={"ans": ans}, changed=["ans"] if ans == n.val else None, check=m, en="Keep the best candidate.", hi="Best candidate rakho.", title=f"at {n.val}"))
    n = n.left if d == "left" else n.right
steps.append(card(V, hl=ans, ok=p, pe=p[1:], vars={"answer": ans}, final=True, en="Walk ended.", hi="Walk khatam."))
b = [card(V, arrays=[arr([1, 3, 4, 6, 7, 8, 10, 13, 14], "inorder", ok=[3])], check="first ≥ 5 → 6", en="Scan sorted values.", hi="Sorted values scan.", title="inorder"), card(V, hl=6, vars={"answer": 6}, final=True, en="Same.", hi="Same.")]
DRY = {"brute": {"input": "root = example BST, x = 5", "steps": b}, "optimal": {"input": "root = example BST, x = 5", "steps": steps}}
