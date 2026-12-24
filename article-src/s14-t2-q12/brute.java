import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public void recoverTree(TreeNode root) {
        // Step 1: inorder values collect karo aur sort → sahi order
        List<Integer> vals = new ArrayList<>();
        collect(root, vals);
        Collections.sort(vals);

        // Step 2: dobara inorder chalo aur sorted values wapas likho
        idx = 0;
        write(root, vals);
    }

    private int idx = 0;

    private void collect(TreeNode n, List<Integer> vals) {
        if (n == null) return;
        collect(n.left, vals);
        vals.add(n.val);
        collect(n.right, vals);
    }

    private void write(TreeNode n, List<Integer> vals) {
        if (n == null) return;
        write(n.left, vals);
        n.val = vals.get(idx++);
        write(n.right, vals);
    }
}
