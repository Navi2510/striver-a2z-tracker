import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to, ser

V = [8, 3, 10, 1, 6, None, 14, None, None, 4, 7, 13]; root = build(V)

K = 3; steps = []
steps.append(card(V, hl=8, ptr={"cur": 8}, check="3 < 8 and 8.left is 3 → delete 8.left", en="Found the parent.", hi="Parent mila.", title="find parent"))
x = root.left
steps.append(card(V, hl=3, ok=[1, 6], check="3 has both children → find rightmost of its left subtree", en="Both sides exist.", hi="Dono sides hain.", title="node 3"))
last = x.left
while last.right: last = last.right
steps.append(card(V, hl=last.val, ptr={"last": last.val}, check=f"rightmost of left subtree = {last.val}", en="Everything on 3's right is bigger than this.", hi="3 ke right ka sab isse bada.", title="rightmost"))
last.right = x.right; root.left = x.left
NV = ser(root)
steps.append(card(NV, hl=[1, 6], check="1.right = 6-subtree; 8.left = 1", en="3 is gone, BST rule holds.", hi="3 gaya, BST rule bana.", title="reconnect"))
steps.append(card(NV, vars={"answer": str(NV).replace("None", "null")}, final=True, en="Valid BST.", hi="Valid BST."))
b = [card(V, arrays=[arr([1, 4, 6, 7, 8, 10, 13, 14], "inorder without 3")], check="collect sorted values except 3", en="Step 1.", hi="Step 1.", title="collect"),
     card([7, 4, 13, 1, 6, 10, 14, None, None, None, None, None, None, None, None], hl=7, check="middle (7) becomes root, recurse on halves", en="Balanced rebuild.", hi="Balanced rebuild.", title="rebuild"),
     card([7, 4, 13, 1, 6, 10, 14], vars={"inorder": "[1, 4, 6, 7, 8, 10, 13, 14]"}, final=True, en="Different shape, same values, valid BST.", hi="Shape alag, values same, valid BST.")]
DRY = {"brute": {"input": "root = example BST, key = 3", "steps": b}, "optimal": {"input": "root = example BST, key = 3", "steps": steps}}
