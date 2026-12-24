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
        // Step 1: inorder = sorted
        List<Integer> vals = new ArrayList<>();
        inorder(root, vals);

        // Step 2: key se chhota aakhri = predecessor, key se bada pehla = successor
        int pred = -1, succ = -1;
        for (int v : vals) {
            if (v < key) pred = v;
            else if (v > key && succ == -1) succ = v;
        }
        return new int[] {pred, succ};
    }

    private void inorder(TreeNode n, List<Integer> vals) {
        if (n == null) return;
        inorder(n.left, vals);
        vals.add(n.val);
        inorder(n.right, vals);
    }
}
