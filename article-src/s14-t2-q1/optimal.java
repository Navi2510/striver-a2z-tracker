import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public int findCeil(TreeNode root, int x) {
        int ans = -1;
        while (root != null) {
            // Step 1: barabar mila → wahi ceil
            if (root.val == x) return x;

            if (root.val > x) {
                // Step 2: ye candidate hai, aur chhota dhoondo → left
                ans = root.val;
                root = root.left;
            } else {
                // Step 3: kaam ka nahi → right jao
                root = root.right;
            }
        }
        return ans;
    }
}
