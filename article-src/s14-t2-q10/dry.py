import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to, ser

V = [8, 3, 10, 1, 6, None, 14, None, None, 4, 7, 13]; root = build(V)

from dryhelp import tree as TT
A1 = [3, 1, 5]; A2 = [4, 2, 6]; r1 = build(A1); r2 = build(A2)
s1 = []; s2 = []; res = []; steps = []
def pl(n, s):
    while n: s.append(n); n = n.left
pl(r1, s1); pl(r2, s2)
def C(msg, title, hl1=None, hl2=None):
    steps.append(tstep([TT(A1, name="BST 1", ok=[x for x in res if x in A1], hl=hl1 or []), TT(A2, name="BST 2", ok=[x for x in res if x in A2], hl=hl2 or [])], arrays=[lst([x.val for x in s1], "s1", hl=[len(s1) - 1] if s1 else None), lst([x.val for x in s2], "s2", hl=[len(s2) - 1] if s2 else None), lst(res, "res", ok=list(range(len(res))))], check=msg, en="Smaller top goes next.", hi="Chhota top agla.", title=title))
C("push left chains: s1 = [3, 1], s2 = [4, 2]", "init")
while s1 or s2:
    use1 = not s2 or (s1 and s1[-1].val <= s2[-1].val); s = s1 if use1 else s2
    n = s.pop(); res.append(n.val); pl(n.right, s)
    C(f"tops → take {n.val} from {'s1' if use1 else 's2'}" + (f", push left chain of {n.right.val}" if n.right else ""), f"take {n.val}", [n.val] if use1 else None, None if use1 else [n.val])
steps.append(tstep([TT(A1, name="BST 1", ok=A1), TT(A2, name="BST 2", ok=A2)], vars={"answer": str(res)}, final=True, en="Merged in O(h1 + h2) extra memory.", hi="O(h1 + h2) extra memory me merge."))
b = [tstep([TT(A1, name="BST 1"), TT(A2, name="BST 2")], arrays=[lst([1, 3, 5], "inorder 1"), lst([2, 4, 6], "inorder 2"), lst([1, 2, 3, 4, 5, 6], "merged")], check="two sorted lists → merge", en="Lists first.", hi="Pehle lists.", title="lists"),
     tstep([TT(A1, name="BST 1", ok=A1), TT(A2, name="BST 2", ok=A2)], vars={"answer": "[1, 2, 3, 4, 5, 6]"}, final=True, en="Same.", hi="Same.")]
DRY = {"brute": {"input": "root1 = [3, 1, 5], root2 = [4, 2, 6]", "steps": b}, "better": {"input": "root1 = [3, 1, 5], root2 = [4, 2, 6]", "steps": b}, "optimal": {"input": "root1 = [3, 1, 5], root2 = [4, 2, 6]", "steps": steps}}
