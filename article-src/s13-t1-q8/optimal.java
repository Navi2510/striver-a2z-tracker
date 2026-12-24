import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public List<List<Integer>> levelOrder(TreeNode root) {
        List<List<Integer>> res = new ArrayList<>();
        if (root == null) return res;

        // Step 1: queue me root
        Queue<TreeNode> q = new LinkedList<>();
        q.add(root);

        while (!q.isEmpty()) {
            // Step 2: abhi queue me jitne hain = ek poora level
            int size = q.size();
            List<Integer> level = new ArrayList<>();

            // Step 3: is level ke saare nikaalo, unke children daalo
            for (int i = 0; i < size; i++) {
                TreeNode node = q.poll();
                level.add(node.val);
                if (node.left != null) q.add(node.left);
                if (node.right != null) q.add(node.right);
            }

            // Step 4: level answer me
            res.add(level);
        }
        return res;
    }
}
