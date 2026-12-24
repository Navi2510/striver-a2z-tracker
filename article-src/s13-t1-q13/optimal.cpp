struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    vector<vector<int>> allTraversals(TreeNode* root) {
        vector<int> pre, in, post;
        if (!root) return {pre, in, post};

        // Step 1: stack me (node, state); state 1 = pehli baar, 2 = left ho gaya, 3 = dono ho gaye
        stack<pair<TreeNode*, int>> st;
        st.push({root, 1});

        while (!st.empty()) {
            auto [node, state] = st.top();
            st.pop();

            if (state == 1) {
                // Step 2: pehli mulakaat → preorder, state 2 karo, left me jao
                pre.push_back(node->val);
                st.push({node, 2});
                if (node->left) st.push({node->left, 1});
            } else if (state == 2) {
                // Step 3: left se wapas → inorder, state 3 karo, right me jao
                in.push_back(node->val);
                st.push({node, 3});
                if (node->right) st.push({node->right, 1});
            } else {
                // Step 4: right se wapas → postorder
                post.push_back(node->val);
            }
        }
        return {pre, in, post};
    }
};
