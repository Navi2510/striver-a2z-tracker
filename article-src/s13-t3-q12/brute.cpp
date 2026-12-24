struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    vector<int> preorderTraversal(TreeNode* root) {
        vector<int> res;
        if (!root) return res;

        // Step 1: stack me root
        stack<TreeNode*> st;
        st.push(root);

        // Step 2: pop, likho, right phir left push (O(h) extra space)
        while (!st.empty()) {
            TreeNode* n = st.top();
            st.pop();
            res.push_back(n->val);
            if (n->right) st.push(n->right);
            if (n->left) st.push(n->left);
        }
        return res;
    }
};
