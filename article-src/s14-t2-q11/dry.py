import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to, ser

V = [8, 3, 10, 1, 6, None, 14, None, None, 4, 7, 13]; root = build(V)

K = 17; lo = []; hi = []; steps = []
n = root
while n: lo.append(n); n = n.left
n = root
while n: hi.append(n); n = n.right
def nx(s):
    n = s.pop(); c = n.right
    while c: s.append(c); c = c.left
    return n.val
def bf(s):
    n = s.pop(); c = n.left
    while c: s.append(c); c = c.right
    return n.val
i = nx(lo); j = bf(hi)
while i < j:
    sm = i + j
    steps.append(card(V, hl=[i, j], arrays=[lst([x.val for x in lo], "lo stack"), lst([x.val for x in hi], "hi stack")], vars={"i": i, "j": j, "sum": sm}, check=(f"{i} + {j} = {sm} == {K} → true" if sm == K else f"{i} + {j} = {sm} {'<' if sm < K else '>'} {K} → move {'i (next)' if sm < K else 'j (before)'}"), en="Two pointers, BST style.", hi="BST style two pointers.", title=f"{i} + {j}"))
    if sm == K: break
    if sm < K: i = nx(lo)
    else: j = bf(hi)
steps.append(card(V, hl=[i, j], vars={"answer": "true"}, final=True, en="4 + 13 = 17.", hi="4 + 13 = 17."))
b = [card(V, arrays=[arr([1, 3, 4, 6, 7, 8, 10, 13, 14], "inorder", ptr={"i": 0, "j": 8})], check="1 + 14 = 15 < 17 → i++", en="Two pointers on the list.", hi="List pe two pointers.", title="1 + 14"),
     card(V, arrays=[arr([1, 3, 4, 6, 7, 8, 10, 13, 14], "inorder", ptr={"i": 1, "j": 8})], check="3 + 14 = 17 → true", en="Found.", hi="Mil gaya.", title="3 + 14"),
     card(V, hl=[3, 14], vars={"answer": "true"}, final=True, en="true.", hi="true.")]
DRY = {"brute": {"input": "root = example BST, k = 17", "steps": b}, "optimal": {"input": "root = example BST, k = 17", "steps": steps}}
