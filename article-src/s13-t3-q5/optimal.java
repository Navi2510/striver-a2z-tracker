import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public List<Integer> distanceK(TreeNode root, TreeNode target, int k) {
        // Step 1: har node ka parent → ab upar bhi ja sakte
        Map<TreeNode, TreeNode> parent = new HashMap<>();
        markParents(root, null, parent);

        // Step 2: target se BFS, teeno taraf (left, right, parent)
        Queue<TreeNode> q = new LinkedList<>();
        Set<TreeNode> seen = new HashSet<>();
        q.add(target);
        seen.add(target);
        int dist = 0;

        while (!q.isEmpty() && dist < k) {
            int size = q.size();
            for (int i = 0; i < size; i++) {
                TreeNode n = q.poll();
                for (TreeNode nb : new TreeNode[] {n.left, n.right, parent.get(n)}) {
                    if (nb != null && seen.add(nb)) q.add(nb);   // pehli baar dekha
                }
            }
            dist++;   // ek ring aur door
        }

        // Step 3: queue me bache = exactly k door
        List<Integer> res = new ArrayList<>();
        for (TreeNode n : q) res.add(n.val);
        return res;
    }

    private void markParents(TreeNode n, TreeNode p, Map<TreeNode, TreeNode> parent) {
        if (n == null) return;
        parent.put(n, p);
        markParents(n.left, n, parent);
        markParents(n.right, n, parent);
    }
}
