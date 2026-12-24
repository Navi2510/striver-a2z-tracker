import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public int maxDepth(TreeNode root) {
        // Step 1: khaali tree ki height 0
        if (root == null) return 0;

        // Step 2: dono subtrees ki height
        int lh = maxDepth(root.left);
        int rh = maxDepth(root.right);

        // Step 3: bada wala + apna 1 level
        return 1 + Math.max(lh, rh);
    }
}
