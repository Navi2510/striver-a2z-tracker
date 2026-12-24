import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    private int count = 0, ans = -1;

    public int kthSmallest(TreeNode root, int k) {
        count = 0;
        ans = -1;
        inorder(root, k);
        return ans;
    }

    private void inorder(TreeNode n, int k) {
        // Step 1: null ya answer mil chuka → ruko
        if (n == null || ans != -1) return;

        // Step 2: left (chhote) pehle
        inorder(n.left, k);

        // Step 3: ye count-th chhota → k pe aate hi answer
        if (++count == k) {
            ans = n.val;
            return;
        }

        // Step 4: right
        inorder(n.right, k);
    }
}
