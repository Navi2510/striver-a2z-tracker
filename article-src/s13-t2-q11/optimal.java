import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public List<Integer> rightSideView(TreeNode root) {
        List<Integer> res = new ArrayList<>();
        dfs(root, 0, res);
        return res;
    }

    private void dfs(TreeNode node, int level, List<Integer> res) {
        if (node == null) return;

        // Step 1: is level pe pehli baar aaye → yahi right se dikhega
        if (level == res.size()) res.add(node.val);

        // Step 2: right pehle, phir left
        dfs(node.right, level + 1, res);
        dfs(node.left, level + 1, res);
    }
}
