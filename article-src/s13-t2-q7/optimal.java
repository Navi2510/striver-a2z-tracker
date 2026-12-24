import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public List<Integer> boundary(TreeNode root) {
        List<Integer> res = new ArrayList<>();
        if (root == null) return res;

        // Step 1: root (agar leaf nahi)
        if (!isLeaf(root)) res.add(root.val);

        // Step 2: left boundary upar se neeche (leaves chhod ke)
        TreeNode cur = root.left;
        while (cur != null) {
            if (!isLeaf(cur)) res.add(cur.val);
            cur = (cur.left != null) ? cur.left : cur.right;
        }

        // Step 3: saari leaves left se right
        addLeaves(root, res);

        // Step 4: right boundary neeche se upar (leaves chhod ke)
        List<Integer> tmp = new ArrayList<>();
        cur = root.right;
        while (cur != null) {
            if (!isLeaf(cur)) tmp.add(cur.val);
            cur = (cur.right != null) ? cur.right : cur.left;
        }
        for (int i = tmp.size() - 1; i >= 0; i--) res.add(tmp.get(i));
        return res;
    }

    private boolean isLeaf(TreeNode n) {
        return n.left == null && n.right == null;
    }

    private void addLeaves(TreeNode n, List<Integer> res) {
        if (isLeaf(n)) {
            res.add(n.val);
            return;
        }
        if (n.left != null) addLeaves(n.left, res);
        if (n.right != null) addLeaves(n.right, res);
    }
}
