import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    private TreeNode first, middle, last, prev;

    public void recoverTree(TreeNode root) {
        first = middle = last = prev = null;
        inorder(root);

        // Step 3: do galti mili → first aur last swap; ek mili (paas paas) → first aur middle
        if (last != null) swap(first, last);
        else swap(first, middle);
    }

    private void inorder(TreeNode n) {
        if (n == null) return;
        inorder(n.left);

        // Step 1: sorted order toota (prev > n)
        if (prev != null && prev.val > n.val) {
            if (first == null) {
                // Step 2a: pehli galti → prev galat jagah, n ko bhi yaad rakho
                first = prev;
                middle = n;
            } else {
                // Step 2b: dusri galti → n galat jagah
                last = n;
            }
        }
        prev = n;

        inorder(n.right);
    }

    private void swap(TreeNode a, TreeNode b) {
        int t = a.val;
        a.val = b.val;
        b.val = t;
    }
}
