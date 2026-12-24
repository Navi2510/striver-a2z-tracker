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
        TreeNode* cur = root;

        while (cur) {
            // Step 1: left nahi → likho, right jao
            if (!cur->left) {
                res.push_back(cur->val);
                cur = cur->right;
            } else {
                // Step 2: left subtree ka sabse right node (inorder predecessor)
                TreeNode* prev = cur->left;
                while (prev->right && prev->right != cur) prev = prev->right;

                if (!prev->right) {
                    // Step 3: pehli baar → wapas aane ka thread banao, left jao
                    prev->right = cur;
                    res.push_back(cur->val);   // preorder: thread banate waqt likho
                    cur = cur->left;
                } else {
                    // Step 4: thread mila → left ho chuka; thread hatao, right jao
                    prev->right = nullptr;
                    cur = cur->right;
                }
            }
        }
        return res;
    }
};
