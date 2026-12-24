import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public TreeNode searchBST(TreeNode root, int val) {
        // Step 1: null → nahi mila
        if (root == null) return null;

        // Step 2: yahi hai?
        if (root.val == val) return root;

        // Step 3: BST property use kiye bina dono taraf dhoondo
        TreeNode l = searchBST(root.left, val);
        return l != null ? l : searchBST(root.right, val);
    }
}
