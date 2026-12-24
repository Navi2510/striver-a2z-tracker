import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    private int best = 0;

    public int diameterOfBinaryTree(TreeNode root) {
        best = 0;
        height(root);
        return best;
    }

    private int height(TreeNode node) {
        // Step 1: null ki height 0
        if (node == null) return 0;

        // Step 2: dono taraf ki height
        int lh = height(node.left);
        int rh = height(node.right);

        // Step 3: is node se guzarta raasta = lh + rh → best update
        best = Math.max(best, lh + rh);

        // Step 4: parent ko apni height do
        return 1 + Math.max(lh, rh);
    }
}
