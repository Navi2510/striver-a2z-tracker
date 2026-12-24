import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public List<Integer> merge(TreeNode root1, TreeNode root2) {
        List<Integer> res = new ArrayList<>();
        Deque<TreeNode> s1 = new ArrayDeque<>(), s2 = new ArrayDeque<>();

        // Step 1: dono BST iterators shuru → left chain push
        pushLeft(root1, s1);
        pushLeft(root2, s2);

        while (!s1.isEmpty() || !s2.isEmpty()) {
            // Step 2: jiska top chhota, wahi agla sorted value
            Deque<TreeNode> s = (s2.isEmpty() || (!s1.isEmpty() && s1.peek().val <= s2.peek().val)) ? s1 : s2;
            TreeNode n = s.pop();
            res.add(n.val);

            // Step 3: us iterator ko aage badhao → right child ki left chain
            pushLeft(n.right, s);
        }
        return res;
    }

    private void pushLeft(TreeNode n, Deque<TreeNode> s) {
        while (n != null) {
            s.push(n);
            n = n.left;
        }
    }
}
