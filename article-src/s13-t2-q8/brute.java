import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public List<List<Integer>> verticalTraversal(TreeNode root) {
        // Step 1: har node ka (col, row, val) collect karo
        List<int[]> all = new ArrayList<>();
        dfs(root, 0, 0, all);

        // Step 2: col, phir row, phir value se sort
        all.sort((a, b) -> a[0] != b[0] ? a[0] - b[0] : a[1] != b[1] ? a[1] - b[1]
                                                                     : a[2] - b[2]);

        // Step 3: same col wale ek list me
        List<List<Integer>> res = new ArrayList<>();
        int prevCol = Integer.MIN_VALUE;
        for (int[] t : all) {
            if (t[0] != prevCol) {
                res.add(new ArrayList<>());
                prevCol = t[0];
            }
            res.get(res.size() - 1).add(t[2]);
        }
        return res;
    }

    private void dfs(TreeNode n, int row, int col, List<int[]> all) {
        if (n == null) return;
        all.add(new int[] {col, row, n.val});
        dfs(n.left, row + 1, col - 1, all);    // left → col − 1
        dfs(n.right, row + 1, col + 1, all);   // right → col + 1
    }
}
