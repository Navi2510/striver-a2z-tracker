import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Codec {
    // Step 1: preorder me likho, null ke liye "#"
    public String serialize(TreeNode root) {
        StringBuilder sb = new StringBuilder();
        ser(root, sb);
        return sb.toString();
    }

    private void ser(TreeNode n, StringBuilder sb) {
        if (n == null) {
            sb.append("#,");
            return;
        }
        sb.append(n.val).append(',');
        ser(n.left, sb);
        ser(n.right, sb);
    }

    // Step 2: same preorder me padho → pehla token root, phir left, phir right
    public TreeNode deserialize(String data) {
        Deque<String> tokens = new ArrayDeque<>(Arrays.asList(data.split(",")));
        return des(tokens);
    }

    private TreeNode des(Deque<String> tokens) {
        String t = tokens.poll();
        if (t == null || t.equals("#") || t.isEmpty()) return null;
        TreeNode n = new TreeNode(Integer.parseInt(t));
        n.left = des(tokens);
        n.right = des(tokens);
        return n;
    }
}
