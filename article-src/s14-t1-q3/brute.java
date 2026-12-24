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
        // Step 1: har node dekho, min aur max update
        int[] ans = {Integer.MAX_VALUE, Integer.MIN_VALUE};
        dfs(root, ans);
        return ans;
    }

    private void dfs(TreeNode n, int[] ans) {
        if (n == null) return;
        ans[0] = Math.min(ans[0], n.val);
        ans[1] = Math.max(ans[1], n.val);
        dfs(n.left, ans);
        dfs(n.right, ans);
    }
}
