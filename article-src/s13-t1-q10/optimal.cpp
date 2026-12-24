struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    vector<int> inorderTraversal(TreeNode* root) {
        vector<int> res;
        stack<TreeNode*> st;
        TreeNode* node = root;

        while (true) {
            // Step 1: jitna left ja sakte, jao aur raaste ke nodes stack me
            if (node) {
                st.push(node);
                node = node->left;
            } else {
                // Step 2: left khatam → stack khaali ho to kaam khatam
                if (st.empty()) break;

                // Step 3: top = abhi ka root → process, phir uske right me jao
                node = st.top();
                st.pop();
                res.push_back(node->val);
                node = node->right;
            }
        }
        return res;
    }
};
