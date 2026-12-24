import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public List<Integer> bottomView(TreeNode root) {
        // col → {depth, value}; har col me sabse neeche wala
        TreeMap<Integer, int[]> map = new TreeMap<>();
        dfs(root, 0, 0, map);

        // Step 3: left col se right col
        List<Integer> res = new ArrayList<>();
        for (int[] v : map.values()) res.add(v[1]);
        return res;
    }

    private void dfs(TreeNode n, int depth, int col, TreeMap<Integer, int[]> map) {
        if (n == null) return;

        // Step 1: neeche ya barabar depth → overwrite (same depth pe baad wala = right wala jeete)
        if (!map.containsKey(col) || depth >= map.get(col)[0]) map.put(col, new int[] {depth, n.val});

        // Step 2: left phir right
        dfs(n.left, depth + 1, col - 1, map);
        dfs(n.right, depth + 1, col + 1, map);
    }
}
