import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public void flatten(TreeNode root) {
        // Step 1: preorder me saare nodes list me
        List<TreeNode> list = new ArrayList<>();
        pre(root, list);

        // Step 2: list ke order me jodo: right = agla, left = null
        for (int i = 0; i + 1 < list.size(); i++) {
            list.get(i).left = null;
            list.get(i).right = list.get(i + 1);
        }
        if (!list.isEmpty()) list.get(list.size() - 1).left = null;
    }

    private void pre(TreeNode n, List<TreeNode> list) {
        if (n == null) return;
        list.add(n);
        pre(n.left, list);
        pre(n.right, list);
    }
}
