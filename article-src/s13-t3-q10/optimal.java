import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    private Map<Integer, Integer> pos = new HashMap<>();

    public TreeNode buildTree(int[] inorder, int[] postorder) {
        // Step 1: inorder value → index
        for (int i = 0; i < inorder.length; i++) pos.put(inorder[i], i);
        return build(postorder, 0, inorder.length - 1, 0, postorder.length - 1);
    }

    private TreeNode build(int[] post, int is, int ie, int ps, int pe) {
        if (ps > pe) return null;

        // Step 2: root = postorder ka aakhri, inorder index map se
        TreeNode root = new TreeNode(post[pe]);
        int k = pos.get(post[pe]);
        int leftSize = k - is;

        // Step 3: left aur right subtree
        root.left = build(post, is, k - 1, ps, ps + leftSize - 1);
        root.right = build(post, k + 1, ie, ps + leftSize, pe - 1);
        return root;
    }
}
