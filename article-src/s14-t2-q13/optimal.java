import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    private int best = 0;

    public int largestBst(TreeNode root) {
        best = 0;
        solve(root);
        return best;
    }

    // returns {min, max, size}; size = -1 matlab BST nahi
    private int[] solve(TreeNode n) {
        // Step 1: null → khaali BST (min = +inf, max = -inf taaki parent ka check pass ho)
        if (n == null) return new int[] {Integer.MAX_VALUE, Integer.MIN_VALUE, 0};

        int[] l = solve(n.left), r = solve(n.right);

        // Step 2: dono BST aur left.max < n < right.min → ye bhi BST
        if (l[2] != -1 && r[2] != -1 && l[1] < n.val && n.val < r[0]) {
            int size = l[2] + r[2] + 1;
            best = Math.max(best, size);
            return new int[] {Math.min(l[0], n.val), Math.max(r[1], n.val), size};
        }

        // Step 3: warna ye (aur iske upar wale) BST nahi
        return new int[] {0, 0, -1};
    }
}
