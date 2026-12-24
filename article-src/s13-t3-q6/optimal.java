import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public int minTime(TreeNode root, int target) {
        // Step 1: parents yaad rakho aur target node dhoondo
        Map<TreeNode, TreeNode> parent = new HashMap<>();
        TreeNode start = null;
        Queue<TreeNode> q = new LinkedList<>();
        q.add(root);
        parent.put(root, null);
        while (!q.isEmpty()) {
            TreeNode n = q.poll();
            if (n.val == target) start = n;
            for (TreeNode c : new TreeNode[] {n.left, n.right}) {
                if (c != null) {
                    parent.put(c, n);
                    q.add(c);
                }
            }
        }

        // Step 2: aag start se har second ek ring failti (left, right, parent)
        Set<TreeNode> burnt = new HashSet<>();
        q.add(start);
        burnt.add(start);
        int time = 0;
        while (!q.isEmpty()) {
            int size = q.size();
            boolean spread = false;
            for (int i = 0; i < size; i++) {
                TreeNode n = q.poll();
                for (TreeNode nb : new TreeNode[] {n.left, n.right, parent.get(n)}) {
                    if (nb != null && burnt.add(nb)) {
                        q.add(nb);
                        spread = true;
                    }
                }
            }

            // Step 3: is second me naya kuch jala → time++
            if (spread) time++;
        }
        return time;
    }
}
