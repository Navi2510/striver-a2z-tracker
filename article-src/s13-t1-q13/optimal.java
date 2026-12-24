import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) {
        this.val = val;
    }
}

class Solution {
    public List<List<Integer>> allTraversals(TreeNode root) {
        List<Integer> pre = new ArrayList<>(), in = new ArrayList<>(), post = new ArrayList<>();
        List<List<Integer>> res = new ArrayList<>();
        res.add(pre);
        res.add(in);
        res.add(post);
        if (root == null) return res;

        // Step 1: stack me (node, state); state 1 = pehli baar, 2 = left ho gaya, 3 = dono ho gaye
        Deque<Object[]> st = new ArrayDeque<>();
        st.push(new Object[] {root, 1});

        while (!st.isEmpty()) {
            Object[] top = st.pop();
            TreeNode node = (TreeNode) top[0];
            int state = (int) top[1];

            if (state == 1) {
                // Step 2: pehli mulakaat → preorder, state 2 karo, left me jao
                pre.add(node.val);
                st.push(new Object[] {node, 2});
                if (node.left != null) st.push(new Object[] {node.left, 1});
            } else if (state == 2) {
                // Step 3: left se wapas → inorder, state 3 karo, right me jao
                in.add(node.val);
                st.push(new Object[] {node, 3});
                if (node.right != null) st.push(new Object[] {node.right, 1});
            } else {
                // Step 4: right se wapas → postorder
                post.add(node.val);
            }
        }
        return res;
    }
}
