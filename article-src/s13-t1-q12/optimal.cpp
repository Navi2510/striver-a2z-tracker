struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    vector<int> postorderTraversal(TreeNode* root) {
        vector<int> res;
        stack<TreeNode*> st;
        TreeNode* cur = root;
        TreeNode* last = nullptr;   // last = abhi abhi process hua node

        while (cur || !st.empty()) {
            // Step 1: left me jitna ja sakte jao
            if (cur) {
                st.push(cur);
                cur = cur->left;
            } else {
                TreeNode* top = st.top();

                // Step 2: right hai aur abhi tak nahi gaye → right me jao
                if (top->right && top->right != last) {
                    cur = top->right;
                } else {
                    // Step 3: dono side ho gayi → ab root process
                    res.push_back(top->val);
                    last = top;
                    st.pop();
                }
            }
        }
        return res;
    }
};
