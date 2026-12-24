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

        while (!st.empty()) {
            // Step 2: top nikaalo aur process karo
            TreeNode* node = st.top();
            st.pop();
            res.push_back(node->val);

            // Step 3: pehle right, phir left daalo → left upar rahega, pehle niklega
            if (node->right) st.push(node->right);
            if (node->left) st.push(node->left);
        }
        return res;
    }
};
