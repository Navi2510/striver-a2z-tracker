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
        Queue<Object[]> q = new LinkedList<>();
        q.add(new Object[] {root, 0L});

        while (!q.isEmpty()) {
            int size = q.size();
            long min = (long) q.peek()[1];   // level ka pehla index
            long first = 0, last = 0;

            for (int i = 0; i < size; i++) {
                Object[] t = q.poll();
                TreeNode n = (TreeNode) t[0];

                // Step 1: index ko level ke pehle index se ghatao → chhota rahega
                long idx = (long) t[1] - min;
                if (i == 0) first = idx;
                if (i == size - 1) last = idx;

                // Step 2: children ke index
                if (n.left != null) q.add(new Object[] {n.left, 2 * idx + 1});
                if (n.right != null) q.add(new Object[] {n.right, 2 * idx + 2});
            }

            // Step 3: width = last − first + 1
            best = Math.max(best, (int) (last - first + 1));
        }
        return best;
    }
}
