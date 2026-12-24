import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public boolean isSumProperty(TreeNode root) {
        // Step 1: null ya leaf → property sahi
        if (root == null || (root.left == null && root.right == null)) return true;

        // Step 2: children ka sum (missing child = 0)
        int sum = 0;
        if (root.left != null) sum += root.left.val;
        if (root.right != null) sum += root.right.val;

        // Step 3: yahan barabar ho aur dono subtrees me bhi
        return root.val == sum && isSumProperty(root.left) && isSumProperty(root.right);
    }
}
