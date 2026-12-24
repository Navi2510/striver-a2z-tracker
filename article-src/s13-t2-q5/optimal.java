import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public boolean isSameTree(TreeNode p, TreeNode q) {
        // Step 1: dono null → same
        if (p == null && q == null) return true;

        // Step 2: ek hi null → alag
        if (p == null || q == null) return false;

        // Step 3: value same aur dono subtrees same
        return p.val == q.val && isSameTree(p.left, q.left) && isSameTree(p.right, q.right);
    }
}
