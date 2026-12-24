import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to, ser

V = [8, 3, 10, 1, 6, None, 14, None, None, 4, 7, 13]; root = build(V)

X = 5; n = root; steps = []; p = []
while True:
    p.append(n.val); side = "left" if X < n.val else "right"; nxt = n.left if side == "left" else n.right
    if nxt is None:
        steps.append(card(V, hl=n.val, ok=p[:-1], pe=p[1:], check=f"{X} {'<' if side == 'left' else '>'} {n.val} and {side} is empty → attach here", en="Found the spot.", hi="Jagah mil gayi.", title=f"at {n.val}"))
        setattr(n, side, type(n)(X)); break
    steps.append(card(V, hl=n.val, ok=p[:-1], pe=p[1:], check=f"{X} {'<' if side == 'left' else '>'} {n.val} → go {side}", en="Same path as a search.", hi="Search jaisa raasta.", title=f"at {n.val}"))
    n = nxt
NV = ser(root)
steps.append(card(NV, hl=X, ok=p, pe=p[1:] + [X], vars={"answer": str(NV).replace("None", "null")}, final=True, en="5 is a new leaf.", hi="5 naya leaf."))
DRY = {"brute": {"input": "root = example BST, val = 5", "steps": steps}, "optimal": {"input": "root = example BST, val = 5", "steps": steps}}
