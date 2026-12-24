import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public List<Integer> postorderTraversal(TreeNode root) {
        List<Integer> res = new ArrayList<>();
        if (root == null) return res;
        Deque<TreeNode> st1 = new ArrayDeque<>(), st2 = new ArrayDeque<>();

        // Step 1: st1 me root
        st1.push(root);

        // Step 2: st1 se nikaalo → st2 me daalo, children (left phir right) st1 me
        while (!st1.isEmpty()) {
            TreeNode node = st1.pop();
            st2.push(node);
            if (node.left != null) st1.push(node.left);
            if (node.right != null) st1.push(node.right);
        }

        // Step 3: st2 ko khaali karo → Left, Right, Root order
        while (!st2.isEmpty()) res.add(st2.pop().val);
        return res;
    }
}
