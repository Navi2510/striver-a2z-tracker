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
    private int pi = 0;

    public TreeNode bstFromPreorder(int[] preorder) {
        // Step 1: BST ka inorder = sorted preorder
        int[] in = preorder.clone();
        Arrays.sort(in);
        for (int i = 0; i < in.length; i++) pos.put(in[i], i);

        // Step 2: preorder + inorder se tree (pichhle step wala tarika)
        pi = 0;
        return build(preorder, 0, in.length - 1);
    }

    private TreeNode build(int[] pre, int lo, int hi) {
        if (lo > hi) return null;
        TreeNode n = new TreeNode(pre[pi++]);   // agla preorder value = root
        int k = pos.get(n.val);
        n.left = build(pre, lo, k - 1);
        n.right = build(pre, k + 1, hi);
        return n;
    }
}
