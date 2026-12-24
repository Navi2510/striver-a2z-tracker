import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public boolean isSymmetric(TreeNode root) {
        return root == null || mirror(root.left, root.right);
    }

    private boolean mirror(TreeNode a, TreeNode b) {
        // Step 1: dono null → mirror
        if (a == null && b == null) return true;

        // Step 2: ek null ya value alag → nahi
        if (a == null || b == null || a.val != b.val) return false;

        // Step 3: bahar wale (a.left, b.right) aur andar wale (a.right, b.left) mirror hon
        return mirror(a.left, b.right) && mirror(a.right, b.left);
    }
}
