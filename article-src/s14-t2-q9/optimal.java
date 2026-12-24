import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public int[] predSucc(TreeNode root, int key) {
        int pred = -1, succ = -1;

        // Step 1: successor → key se bada mila to candidate, aur chhota dhoondo (left)
        TreeNode cur = root;
        while (cur != null) {
            if (cur.val > key) {
                succ = cur.val;
                cur = cur.left;
            } else {
                cur = cur.right;
            }
        }

        // Step 2: predecessor → key se chhota mila to candidate, aur bada dhoondo (right)
        cur = root;
        while (cur != null) {
            if (cur.val < key) {
                pred = cur.val;
                cur = cur.right;
            } else {
                cur = cur.left;
            }
        }
        return new int[] {pred, succ};
    }
}
