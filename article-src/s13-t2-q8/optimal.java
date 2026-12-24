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
        // col → (row → values sorted)
        TreeMap<Integer, TreeMap<Integer, PriorityQueue<Integer>>> map = new TreeMap<>();

        // Step 1: BFS me (node, row, col)
        Queue<Object[]> q = new LinkedList<>();
        q.add(new Object[] {root, 0, 0});
        while (!q.isEmpty()) {
            Object[] t = q.poll();
            TreeNode n = (TreeNode) t[0];
            int row = (int) t[1], col = (int) t[2];

            // Step 2: map me sahi col aur row pe daalo
            map.computeIfAbsent(col, k -> new TreeMap<>()).computeIfAbsent(row, k -> new PriorityQueue<>()).add(n.val);

            if (n.left != null) q.add(new Object[] {n.left, row + 1, col - 1});
            if (n.right != null) q.add(new Object[] {n.right, row + 1, col + 1});
        }

        // Step 3: col order me, har col me row order me, har row me chhote se bade
        List<List<Integer>> res = new ArrayList<>();
        for (TreeMap<Integer, PriorityQueue<Integer>> rows : map.values()) {
            List<Integer> colList = new ArrayList<>();
            for (PriorityQueue<Integer> pq : rows.values()) {
                while (!pq.isEmpty()) colList.add(pq.poll());
            }
            res.add(colList);
        }
        return res;
    }
}
