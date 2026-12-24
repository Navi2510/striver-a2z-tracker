import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public List<List<Integer>> zigzagLevelOrder(TreeNode root) {
        List<List<Integer>> res = new ArrayList<>();
        if (root == null) return res;
        Queue<TreeNode> q = new LinkedList<>();
        q.add(root);
        boolean leftToRight = true;

        while (!q.isEmpty()) {
            int size = q.size();
            Integer[] level = new Integer[size];

            for (int i = 0; i < size; i++) {
                TreeNode node = q.poll();

                // Step 1: direction ke hisaab se seedha sahi jagah pe rakho
                int idx = leftToRight ? i : size - 1 - i;
                level[idx] = node.val;

                if (node.left != null) q.add(node.left);
                if (node.right != null) q.add(node.right);
            }

            // Step 2: level add, direction palto
            res.add(Arrays.asList(level));
            leftToRight = !leftToRight;
        }
        return res;
    }
}
