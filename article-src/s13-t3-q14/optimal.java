import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public void flatten(TreeNode root) {
        TreeNode cur = root;
        while (cur != null) {
            if (cur.left != null) {
                // Step 1: left subtree ka sabse right node
                TreeNode prev = cur.left;
                while (prev.right != null) prev = prev.right;

                // Step 2: cur ka right usse jodo, left ko right pe le aao
                prev.right = cur.right;
                cur.right = cur.left;
                cur.left = null;
            }

            // Step 3: aage badho
            cur = cur.right;
        }
    }
}
