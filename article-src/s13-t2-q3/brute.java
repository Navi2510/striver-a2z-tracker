import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public int diameterOfBinaryTree(TreeNode root) {
        if (root == null) return 0;

        // Step 1: is node se guzarne wala sabse lamba raasta = lh + rh (edges)
        int through = height(root.left) + height(root.right);

        // Step 2: ho sakta raasta root se na guzre → subtrees me bhi dekho
        int inLeft = diameterOfBinaryTree(root.left);
        int inRight = diameterOfBinaryTree(root.right);
        return Math.max(through, Math.max(inLeft, inRight));
    }

    private int height(TreeNode node) {
        if (node == null) return 0;
        return 1 + Math.max(height(node.left), height(node.right));
    }
}
