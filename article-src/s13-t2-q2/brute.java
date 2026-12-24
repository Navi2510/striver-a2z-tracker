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
        // Step 1: khaali tree balanced
        if (root == null) return true;

        // Step 2: is node pe left aur right height ka farak
        int lh = height(root.left), rh = height(root.right);
        if (Math.abs(lh - rh) > 1) return false;

        // Step 3: dono subtrees bhi balanced hone chahiye
        return isBalanced(root.left) && isBalanced(root.right);
    }

    private int height(TreeNode node) {
        if (node == null) return 0;
        return 1 + Math.max(height(node.left), height(node.right));
    }
}
