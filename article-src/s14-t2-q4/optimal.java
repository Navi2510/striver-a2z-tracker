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
        if (root == null) return null;

        // Step 1: root hi delete karna hai
        if (root.val == key) return helper(root);

        // Step 2: key dhoondo, parent yaad rakhte hue
        TreeNode cur = root;
        while (cur != null) {
            if (key < cur.val) {
                if (cur.left != null && cur.left.val == key) {
                    cur.left = helper(cur.left);   // left child hatao
                    break;
                }
                cur = cur.left;
            } else {
                if (cur.right != null && cur.right.val == key) {
                    cur.right = helper(cur.right);   // right child hatao
                    break;
                }
                cur = cur.right;
            }
        }
        return root;
    }

    // node hata ke uski jagah aane wala subtree return karo
    private TreeNode helper(TreeNode node) {
        // Step 3: ek taraf khaali → dusri taraf hi jagah le legi
        if (node.left == null) return node.right;
        if (node.right == null) return node.left;

        // Step 4: dono hain → right subtree ko left subtree ke sabse right node pe latkao
        TreeNode last = node.left;
        while (last.right != null) last = last.right;
        last.right = node.right;
        return node.left;
    }
}
