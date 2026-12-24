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
        List<Integer> res = new ArrayList<>();
        if (root == null) return res;
        TreeMap<Integer, Integer> map = new TreeMap<>();   // col → aakhri dikhne wala

        // Step 1: BFS → neeche wale levels baad me aate
        Queue<Object[]> q = new LinkedList<>();
        q.add(new Object[] {root, 0});
        while (!q.isEmpty()) {
            Object[] t = q.poll();
            TreeNode n = (TreeNode) t[0];
            int col = (int) t[1];

            // Step 2: har baar overwrite → aakhir me sabse neeche wala bachega
            map.put(col, n.val);

            if (n.left != null) q.add(new Object[] {n.left, col - 1});
            if (n.right != null) q.add(new Object[] {n.right, col + 1});
        }

        // Step 3: left se right
        res.addAll(map.values());
        return res;
    }
}
