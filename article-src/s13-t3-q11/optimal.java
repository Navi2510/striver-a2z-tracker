import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Codec {
    // Step 1: level order, null bhi "#" likho
    public String serialize(TreeNode root) {
        if (root == null) return "";
        StringBuilder sb = new StringBuilder();
        Queue<TreeNode> q = new LinkedList<>();
        q.add(root);
        while (!q.isEmpty()) {
            TreeNode n = q.poll();
            if (n == null) {
                sb.append("#,");
                continue;
            }
            sb.append(n.val).append(',');
            q.add(n.left);   // null bhi queue me (marker ke liye)
            q.add(n.right);
        }
        return sb.toString();
    }

    // Step 2: same level order me wapas jodo; har node ke liye agle do tokens = children
    public TreeNode deserialize(String data) {
        if (data.isEmpty()) return null;
        String[] t = data.split(",");
        TreeNode root = new TreeNode(Integer.parseInt(t[0]));
        Queue<TreeNode> q = new LinkedList<>();
        q.add(root);
        int i = 1;
        while (!q.isEmpty() && i < t.length) {
            TreeNode n = q.poll();
            if (!t[i].equals("#")) {
                n.left = new TreeNode(Integer.parseInt(t[i]));
                q.add(n.left);
            }
            i++;
            if (i < t.length && !t[i].equals("#")) {
                n.right = new TreeNode(Integer.parseInt(t[i]));
                q.add(n.right);
            }
            i++;
        }
        return root;
    }
}
