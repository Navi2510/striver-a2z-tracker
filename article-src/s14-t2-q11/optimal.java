import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public boolean findTarget(TreeNode root, int k) {
        // Step 1: do iterators: lo = chhote se bade (next), hi = bade se chhote (before)
        Deque<TreeNode> lo = new ArrayDeque<>(), hi = new ArrayDeque<>();
        for (TreeNode n = root; n != null; n = n.left) lo.push(n);
        for (TreeNode n = root; n != null; n = n.right) hi.push(n);
        if (lo.isEmpty()) return false;
        int i = next(lo), j = before(hi);

        // Step 2: two pointers jaisa, bas list ki jagah iterators
        while (i < j) {
            if (i + j == k) return true;
            if (i + j < k) i = next(lo);
            else j = before(hi);
        }
        return false;
    }

    private int next(Deque<TreeNode> s) {
        TreeNode n = s.pop();
        for (TreeNode c = n.right; c != null; c = c.left) s.push(c);   // right ki left chain
        return n.val;
    }

    private int before(Deque<TreeNode> s) {
        TreeNode n = s.pop();
        for (TreeNode c = n.left; c != null; c = c.right) s.push(c);   // left ki right chain
        return n.val;
    }
}
