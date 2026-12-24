import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public int[] minMax(TreeNode root) {
        // Step 1: min = sabse left node
        TreeNode n = root;
        while (n.left != null) n = n.left;
        int mn = n.val;

        // Step 2: max = sabse right node
        n = root;
        while (n.right != null) n = n.right;
        return new int[] {mn, n.val};
    }
}
