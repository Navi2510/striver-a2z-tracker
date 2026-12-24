import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public TreeNode insertIntoBST(TreeNode root, int val) {
        // Step 1: khaali jagah mil gayi → naya node yahin
        if (root == null) return new TreeNode(val);

        // Step 2: chhota → left subtree me daalo, bada → right me
        if (val < root.val) root.left = insertIntoBST(root.left, val);
        else root.right = insertIntoBST(root.right, val);
        return root;
    }
}
