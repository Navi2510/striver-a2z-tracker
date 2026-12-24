import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public int countNodes(TreeNode root) {
        // Step 1: null → 0
        if (root == null) return 0;

        // Step 2: har node gino
        return 1 + countNodes(root.left) + countNodes(root.right);
    }
}
