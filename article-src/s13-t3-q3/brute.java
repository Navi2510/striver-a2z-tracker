import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public int widthOfBinaryTree(TreeNode root) {
        if (root == null) return 0;
        int best = 0;

        // Step 1: har node ko heap jaisa index: left = 2i + 1, right = 2i + 2
        Queue<Object[]> q = new LinkedList<>();
        q.add(new Object[] {root, 0L});

        while (!q.isEmpty()) {
            int size = q.size();
            long first = 0, last = 0;
            for (int i = 0; i < size; i++) {
                Object[] t = q.poll();
                TreeNode n = (TreeNode) t[0];
                long idx = (long) t[1];

                // Step 2: level ka pehla aur aakhri index
                if (i == 0) first = idx;
                if (i == size - 1) last = idx;
                if (n.left != null) q.add(new Object[] {n.left, 2 * idx + 1});
                if (n.right != null) q.add(new Object[] {n.right, 2 * idx + 2});
            }

            // Step 3: width = last − first + 1 (deep tree me index overflow ho sakta!)
            best = Math.max(best, (int) (last - first + 1));
        }
        return best;
    }
}
