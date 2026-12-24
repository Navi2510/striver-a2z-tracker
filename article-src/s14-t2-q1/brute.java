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
        // Step 1: inorder = sorted list
        List<Integer> vals = new ArrayList<>();
        inorder(root, vals);

        // Step 2: sorted list me ceil dhoondo
        int ans = -1;
        for (int v : vals) {
            if (v >= x) {
                ans = v;
                break;
            }   // pehla bada/barabar
        }
        return ans;
    }

    private void inorder(TreeNode n, List<Integer> vals) {
        if (n == null) return;
        inorder(n.left, vals);
        vals.add(n.val);
        inorder(n.right, vals);
    }
}
