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
        return check(root, Long.MIN_VALUE, Long.MAX_VALUE);
    }

    // node ki value (low, high) ke beech honi chahiye
    private boolean check(TreeNode n, long low, long high) {
        // Step 1: null theek
        if (n == null) return true;

        // Step 2: range se bahar → BST nahi
        if (n.val <= low || n.val >= high) return false;

        // Step 3: left me upper limit = n.val, right me lower limit = n.val
        return check(n.left, low, n.val) && check(n.right, n.val, high);
    }
}
