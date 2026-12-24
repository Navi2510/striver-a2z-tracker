import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public List<Integer> inorderTraversal(TreeNode root) {
        List<Integer> res = new ArrayList<>();
        dfs(root, res);
        return res;
    }

    // order: Left → Root → Right
    private void dfs(TreeNode node, List<Integer> res) {
        // Step 1: null pe ruk jao
        if (node == null) return;

        // Step 2
        dfs(node.left, res);   // left subtree

        // Step 3
        res.add(node.val);   // root process

        // Step 4
        dfs(node.right, res);   // right subtree
    }
}
