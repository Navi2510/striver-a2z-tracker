import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    private int best;

    public int maxPathSum(TreeNode root) {
        best = Integer.MIN_VALUE;
        down(root);
        return best;
    }

    private int down(TreeNode node) {
        // Step 1: null kuch nahi deta
        if (node == null) return 0;

        // Step 2: dono taraf ka best; negative ho to 0 (mat lo)
        int l = Math.max(0, down(node.left));
        int r = Math.max(0, down(node.right));

        // Step 3: yahan mudne wala raasta → best update
        best = Math.max(best, node.val + l + r);

        // Step 4: parent ko sirf ek taraf de sakte
        return node.val + Math.max(l, r);
    }
}
