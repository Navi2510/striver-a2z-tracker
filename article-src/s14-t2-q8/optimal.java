import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    private int i = 0;

    public TreeNode bstFromPreorder(int[] preorder) {
        i = 0;
        return build(preorder, Integer.MAX_VALUE);
    }

    // bound = is subtree me allowed sabse badi value (exclusive)
    private TreeNode build(int[] pre, int bound) {
        // Step 1: values khatam ya agla value bound se bada → ye subtree khatam
        if (i == pre.length || pre[i] > bound) return null;

        // Step 2: agla value = is subtree ka root
        TreeNode root = new TreeNode(pre[i++]);

        // Step 3: left me bound = root.val, right me wahi purana bound
        root.left = build(pre, root.val);
        root.right = build(pre, bound);
        return root;
    }
}
