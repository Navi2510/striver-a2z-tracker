import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public TreeNode buildTree(int[] inorder, int[] postorder) {
        return build(inorder, 0, inorder.length - 1, postorder, 0, postorder.length - 1);
    }

    private TreeNode build(int[] in, int is, int ie, int[] post, int ps, int pe) {
        if (ps > pe) return null;

        // Step 1: postorder ka aakhri = root
        TreeNode root = new TreeNode(post[pe]);

        // Step 2: inorder me root dhoondo (linear search)
        int k = is;
        while (in[k] != post[pe]) k++;
        int leftSize = k - is;

        // Step 3: postorder me pehle leftSize = left subtree, phir right, phir root
        root.left = build(in, is, k - 1, post, ps, ps + leftSize - 1);
        root.right = build(in, k + 1, ie, post, ps + leftSize, pe - 1);
        return root;
    }
}
