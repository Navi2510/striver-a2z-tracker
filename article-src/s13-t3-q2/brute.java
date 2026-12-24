import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public TreeNode lowestCommonAncestor(TreeNode root, TreeNode p, TreeNode q) {
        // Step 1: root se p aur root se q ke raaste
        List<TreeNode> a = new ArrayList<>(), b = new ArrayList<>();
        path(root, p, a);
        path(root, q, b);

        // Step 2: dono raaste jab tak same, aage badho; aakhri common = LCA
        TreeNode lca = null;
        for (int i = 0; i < a.size() && i < b.size() && a.get(i) == b.get(i); i++) lca = a.get(i);
        return lca;
    }

    private boolean path(TreeNode node, TreeNode t, List<TreeNode> out) {
        if (node == null) return false;
        out.add(node);
        if (node == t || path(node.left, t, out) || path(node.right, t, out)) return true;
        out.remove(out.size() - 1);
        return false;
    }
}
