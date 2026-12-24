import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public boolean isSameTree(TreeNode p, TreeNode q) {
        // Step 1: dono ka preorder nulls ke saath string me
        StringBuilder a = new StringBuilder(), b = new StringBuilder();
        ser(p, a);
        ser(q, b);

        // Step 2: strings same → trees same
        return a.toString().equals(b.toString());
    }

    private void ser(TreeNode node, StringBuilder sb) {
        if (node == null) {
            sb.append("#,");   // null bhi likho, warna shape kho jaati
            return;
        }
        sb.append(node.val).append(',');
        ser(node.left, sb);
        ser(node.right, sb);
    }
}
