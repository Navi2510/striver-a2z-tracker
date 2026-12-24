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
        Deque<TreeNode> st = new ArrayDeque<>();
        TreeNode cur = root, last = null;   // last = abhi abhi process hua node

        while (cur != null || !st.isEmpty()) {
            // Step 1: left me jitna ja sakte jao
            if (cur != null) {
                st.push(cur);
                cur = cur.left;
            } else {
                TreeNode top = st.peek();

                // Step 2: right hai aur abhi tak nahi gaye → right me jao
                if (top.right != null && top.right != last) {
                    cur = top.right;
                } else {
                    // Step 3: dono side ho gayi → ab root process
                    res.add(top.val);
                    last = st.pop();
                }
            }
        }
        return res;
    }
}
