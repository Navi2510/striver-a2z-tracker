import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public TreeNode buildTree(int[] preorder, int[] inorder) {
        return build(preorder, 0, preorder.length - 1, inorder, 0, inorder.length - 1);
    }

    private TreeNode build(int[] pre, int ps, int pe, int[] in, int is, int ie) {
        if (ps > pe) return null;

        // Step 1: preorder ka pehla = root
        TreeNode root = new TreeNode(pre[ps]);

        // Step 2: inorder me root dhoondo (linear search)
        int k = is;
        while (in[k] != pre[ps]) k++;
        int leftSize = k - is;   // root ke left me kitne

        // Step 3: dono hisse alag se banao
        root.left = build(pre, ps + 1, ps + leftSize, in, is, k - 1);
        root.right = build(pre, ps + leftSize + 1, pe, in, k + 1, ie);
        return root;
    }
}
