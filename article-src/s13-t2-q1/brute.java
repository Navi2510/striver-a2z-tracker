import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public int maxDepth(TreeNode root) {
        if (root == null) return 0;

        // Step 1: level order chalao
        Queue<TreeNode> q = new LinkedList<>();
        q.add(root);
        int levels = 0;

        while (!q.isEmpty()) {
            // Step 2: ek poora level nikaalo
            int size = q.size();
            for (int i = 0; i < size; i++) {
                TreeNode node = q.poll();
                if (node.left != null) q.add(node.left);
                if (node.right != null) q.add(node.right);
            }

            // Step 3: har level pe +1
            levels++;
        }
        return levels;
    }
}
