import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public boolean isBalanced(TreeNode root) {
        return check(root) != -1;
    }

    // height return karta, ya -1 agar kahin bhi unbalanced
    private int check(TreeNode node) {
        // Step 1: null ki height 0
        if (node == null) return 0;

        // Step 2: left check; -1 aaya to aage mat jao
        int lh = check(node.left);
        if (lh == -1) return -1;

        // Step 3: right check
        int rh = check(node.right);
        if (rh == -1) return -1;

        // Step 4: yahan farak > 1 → -1
        if (Math.abs(lh - rh) > 1) return -1;

        // Step 5: sab theek → height
        return 1 + Math.max(lh, rh);
    }
}
