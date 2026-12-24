import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public boolean isSymmetric(TreeNode root) {
        // Step 1: level order, nulls ko bhi jagah do
        List<TreeNode> level = new ArrayList<>();
        level.add(root);

        while (!level.isEmpty()) {
            // Step 2: level palindrome hai? (null = null, values same)
            for (int i = 0, j = level.size() - 1; i < j; i++, j--) {
                TreeNode a = level.get(i), b = level.get(j);
                if (a == null && b == null) continue;
                if (a == null || b == null || a.val != b.val) return false;
            }

            // Step 3: agla level (null ke children nahi)
            List<TreeNode> next = new ArrayList<>();
            for (TreeNode n : level) {
                if (n != null) {
                    next.add(n.left);
                    next.add(n.right);
                }
            }
            level = next;
        }
        return true;
    }
}
