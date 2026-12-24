import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public boolean findTarget(TreeNode root, int k) {
        // Step 1: inorder = sorted list
        List<Integer> v = new ArrayList<>();
        inorder(root, v);

        // Step 2: sorted list pe two pointers
        int i = 0, j = v.size() - 1;
        while (i < j) {
            int sum = v.get(i) + v.get(j);
            if (sum == k) return true;
            if (sum < k) i++;   // sum chhota → bada chhota number lo
            else j--;           // sum bada → bada number chhoda
        }
        return false;
    }
    private void inorder(TreeNode n, List<Integer> out) {
        if (n == null) return;
        inorder(n.left, out);
        out.add(n.val);
        inorder(n.right, out);
    }
}
