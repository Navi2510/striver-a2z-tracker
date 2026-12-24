import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    private TreeNode prev = null;   // list me abhi tak bana hissa ka head

    public void flatten(TreeNode root) {
        // Step 1: ulta preorder (right, left, root) → list peeche se banti
        if (root == null) return;
        flatten(root.right);
        flatten(root.left);

        // Step 2: root ko bane hue hisse ke aage jodo
        root.right = prev;
        root.left = null;
        prev = root;
    }
}
