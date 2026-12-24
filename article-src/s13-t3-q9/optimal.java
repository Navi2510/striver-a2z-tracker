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

    public TreeNode buildTree(int[] preorder, int[] inorder) {
        // Step 1: inorder value → index, O(1) lookup ke liye
        for (int i = 0; i < inorder.length; i++) pos.put(inorder[i], i);
        return build(preorder, 0, preorder.length - 1, 0, inorder.length - 1);
    }

    private TreeNode build(int[] pre, int ps, int pe, int is, int ie) {
        if (ps > pe) return null;

        // Step 2: root = preorder ka pehla, inorder me uski jagah map se
        TreeNode root = new TreeNode(pre[ps]);
        int k = pos.get(pre[ps]);
        int leftSize = k - is;

        // Step 3: left aur right subtree recursively
        root.left = build(pre, ps + 1, ps + leftSize, is, k - 1);
        root.right = build(pre, ps + leftSize + 1, pe, k + 1, ie);
        return root;
    }
}
