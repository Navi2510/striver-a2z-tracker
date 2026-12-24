import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public int largestBst(TreeNode root) {
        if (root == null) return 0;

        // Step 1: ye poora subtree BST hai → uska size hi answer
        if (isBST(root, Long.MIN_VALUE, Long.MAX_VALUE)) return size(root);

        // Step 2: warna dono subtrees me dhoondo
        return Math.max(largestBst(root.left), largestBst(root.right));
    }

    private boolean isBST(TreeNode n, long lo, long hi) {
        if (n == null) return true;
        if (n.val <= lo || n.val >= hi) return false;
        return isBST(n.left, lo, n.val) && isBST(n.right, n.val, hi);
    }

    private int size(TreeNode n) {
        return n == null ? 0 : 1 + size(n.left) + size(n.right);
    }
}
