import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public List<Integer> rootToNodePath(TreeNode root, int x) {
        List<Integer> path = new ArrayList<>();
        dfs(root, x, path);
        return path;
    }

    private boolean dfs(TreeNode node, int x, List<Integer> path) {
        // Step 1: null → yahan nahi mila
        if (node == null) return false;

        // Step 2: raaste me daalo
        path.add(node.val);

        // Step 3: yahi target, ya left/right me mila → true
        if (node.val == x) return true;
        if (dfs(node.left, x, path) || dfs(node.right, x, path)) return true;

        // Step 4: kahin nahi mila → raaste se hatao (backtrack)
        path.remove(path.size() - 1);
        return false;
    }
}
