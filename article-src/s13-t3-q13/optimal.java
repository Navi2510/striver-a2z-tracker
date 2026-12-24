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
        TreeNode cur = root;

        while (cur != null) {
            // Step 1: left nahi → likho, right jao
            if (cur.left == null) {
                res.add(cur.val);
                cur = cur.right;
            } else {
                // Step 2: left subtree ka sabse right node (inorder predecessor)
                TreeNode prev = cur.left;
                while (prev.right != null && prev.right != cur) prev = prev.right;

                if (prev.right == null) {
                    // Step 3: pehli baar → wapas aane ka thread banao, left jao
                    prev.right = cur;
                    cur = cur.left;
                } else {
                    // Step 4: thread mila → left ho chuka; thread hatao, right jao
                    prev.right = null;
                    res.add(cur.val);   // inorder: left khatam → ab likho
                    cur = cur.right;
                }
            }
        }
        return res;
    }
}
