import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public TreeNode deleteNode(TreeNode root, int key) {
        // Step 1: inorder (sorted) me saari values, key chhod ke
        List<Integer> vals = new ArrayList<>();
        inorder(root, key, vals);

        // Step 2: sorted values se naya balanced BST
        return build(vals, 0, vals.size() - 1);
    }

    private void inorder(TreeNode n, int key, List<Integer> vals) {
        if (n == null) return;
        inorder(n.left, key, vals);
        if (n.val != key) vals.add(n.val);
        inorder(n.right, key, vals);
    }

    private TreeNode build(List<Integer> v, int lo, int hi) {
        if (lo > hi) return null;
        int mid = (lo + hi) / 2;   // beech wala root
        TreeNode n = new TreeNode(v.get(mid));
        n.left = build(v, lo, mid - 1);
        n.right = build(v, mid + 1, hi);
        return n;
    }
}
