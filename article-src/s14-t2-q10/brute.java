import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public List<Integer> merge(TreeNode root1, TreeNode root2) {
        // Step 1: dono trees ki saari values ek list me
        List<Integer> all = new ArrayList<>();
        inorder(root1, all);
        inorder(root2, all);

        // Step 2: sort
        Collections.sort(all);
        return all;
    }
    private void inorder(TreeNode n, List<Integer> out) {
        if (n == null) return;
        inorder(n.left, out);
        out.add(n.val);
        inorder(n.right, out);
    }
}
