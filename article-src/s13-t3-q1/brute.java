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
        if (root == null) return path;

        // Step 1: BFS se har node ka parent yaad rakho, target dhoondo
        Map<TreeNode, TreeNode> parent = new HashMap<>();
        Queue<TreeNode> q = new LinkedList<>();
        q.add(root);
        parent.put(root, null);
        TreeNode target = null;
        while (!q.isEmpty()) {
            TreeNode n = q.poll();
            if (n.val == x) target = n;
            for (TreeNode c : new TreeNode[] {n.left, n.right}) {
                if (c != null) {
                    parent.put(c, n);
                    q.add(c);
                }
            }
        }

        // Step 2: target se parent parent karke upar chalo
        for (TreeNode cur = target; cur != null; cur = parent.get(cur)) path.add(cur.val);

        // Step 3: upar se neeche ka order chahiye → ulta
        Collections.reverse(path);
        return path;
    }
}
