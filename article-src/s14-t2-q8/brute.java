import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public TreeNode bstFromPreorder(int[] preorder) {
        // Step 1: pehla root
        TreeNode root = new TreeNode(preorder[0]);

        // Step 2: baaki ek ek karke normal BST insert
        for (int i = 1; i < preorder.length; i++) insert(root, preorder[i]);
        return root;
    }

    private void insert(TreeNode root, int v) {
        TreeNode cur = root;
        while (true) {
            if (v < cur.val) {
                if (cur.left == null) {
                    cur.left = new TreeNode(v);
                    return;
                }
                cur = cur.left;
            } else {
                if (cur.right == null) {
                    cur.right = new TreeNode(v);
                    return;
                }
                cur = cur.right;
            }
        }
    }
}
