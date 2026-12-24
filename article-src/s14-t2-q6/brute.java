import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public boolean isValidBST(TreeNode root) {
        if (root == null) return true;

        // Step 1: left me sabse bada < root < right me sabse chhota
        if (root.left != null && maxOf(root.left) >= root.val) return false;
        if (root.right != null && minOf(root.right) <= root.val) return false;

        // Step 2: dono subtrees bhi BST
        return isValidBST(root.left) && isValidBST(root.right);
    }

    private int maxOf(TreeNode n) {
        if (n == null) return Integer.MIN_VALUE;
        return Math.max(n.val, Math.max(maxOf(n.left), maxOf(n.right)));
    }

    private int minOf(TreeNode n) {
        if (n == null) return Integer.MAX_VALUE;
        return Math.min(n.val, Math.min(minOf(n.left), minOf(n.right)));
    }
}
