import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public int countNodes(TreeNode root) {
        if (root == null) return 0;

        // Step 1: sabse left aur sabse right raaste ki lambai
        int lh = 0, rh = 0;
        for (TreeNode n = root; n != null; n = n.left) lh++;
        for (TreeNode n = root; n != null; n = n.right) rh++;

        // Step 2: barabar → perfect tree → 2^h − 1, bina gine
        if (lh == rh) return (1 << lh) - 1;

        // Step 3: warna 1 + dono subtrees (ek to perfect hoga)
        return 1 + countNodes(root.left) + countNodes(root.right);
    }
}
