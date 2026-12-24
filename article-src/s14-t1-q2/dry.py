import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to, ser

V = [8, 3, 10, 1, 6, None, 14, None, None, 4, 7, 13]; root = build(V)

X = 7; path = []; n = root; steps = []
while n and n.val != X:
    path.append(n.val); d = "left" if X < n.val else "right"
    steps.append(card(V, hl=n.val, ok=path[:-1], pe=path[1:], ptr={"root": n.val}, check=f"{X} {'<' if X < n.val else '>'} {n.val} → go {d}", en="Skip the other side completely.", hi="Dusri side poori skip.", title=f"at {n.val}"))
    n = n.left if X < n.val else n.right
path.append(n.val)
steps.append(card(V, hl=n.val, ok=path[:-1], pe=path[1:], ptr={"root": n.val}, check=f"{n.val} == {X} → found", en="Return this node.", hi="Ye node return.", title="found"))
steps.append(card(V, ok=path, pe=path[1:], vars={"answer": "[7]", "visited": len(path)}, final=True, en="4 nodes visited out of 9.", hi="9 me se 4 nodes."))
b = [card(V, ok=[8, 3, 1, 6, 4, 7], check="DFS order 8, 3, 1, 6, 4, 7 → found at the 6th visit", en="Visits nodes that can't contain 7.", hi="Aise nodes bhi jahan 7 ho hi nahi sakta.", title="DFS"), card(V, hl=7, vars={"answer": "[7]"}, final=True, en="Same answer, more work.", hi="Same answer, zyada kaam.")]
DRY = {"brute": {"input": "root = [8, 3, 10, 1, 6, null, 14, null, null, 4, 7, 13], val = 7", "steps": b}, "optimal": {"input": "root = [8, 3, 10, 1, 6, null, 14, null, null, 4, 7, 13], val = 7", "steps": steps}}
