import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public int kthSmallest(TreeNode root, int k) {
        // Step 1: inorder = sorted
        List<Integer> vals = new ArrayList<>();
        inorder(root, vals);

        // Step 2: k-th (1-based)
        return vals.get(k - 1);
    }

    private void inorder(TreeNode n, List<Integer> vals) {
        if (n == null) return;
        inorder(n.left, vals);
        vals.add(n.val);
        inorder(n.right, vals);
    }
}
