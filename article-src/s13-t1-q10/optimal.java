import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public List<Integer> inorderTraversal(TreeNode root) {
        List<Integer> res = new ArrayList<>();
        Deque<TreeNode> st = new ArrayDeque<>();
        TreeNode node = root;

        while (true) {
            // Step 1: jitna left ja sakte, jao aur raaste ke nodes stack me
            if (node != null) {
                st.push(node);
                node = node.left;
            } else {
                // Step 2: left khatam → stack khaali ho to kaam khatam
                if (st.isEmpty()) break;

                // Step 3: top = abhi ka root → process, phir uske right me jao
                node = st.pop();
                res.add(node.val);
                node = node.right;
            }
        }
        return res;
    }
}
