import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public int maxPathSum(TreeNode root) {
        if (root == null) return Integer.MIN_VALUE;

        // Step 1: raasta jiska sabse ooncha node yahi hai = val + best down left + best down right
        int here = root.val + Math.max(0, down(root.left)) + Math.max(0, down(root.right));

        // Step 2: subtrees me bhi try karo
        return Math.max(here, Math.max(maxPathSum(root.left), maxPathSum(root.right)));
    }

    // node se neeche ek hi taraf jaata sabse bada sum
    private int down(TreeNode node) {
        if (node == null) return 0;
        return node.val + Math.max(0, Math.max(down(node.left), down(node.right)));
    }
}
