struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    void flatten(TreeNode* root) {
        TreeNode* cur = root;
        while (cur) {
            if (cur->left) {
                // Step 1: left subtree ka sabse right node
                TreeNode* prev = cur->left;
                while (prev->right) prev = prev->right;

                // Step 2: cur ka right usse jodo, left ko right pe le aao
                prev->right = cur->right;
                cur->right = cur->left;
                cur->left = nullptr;
            }

            // Step 3: aage badho
            cur = cur->right;
        }
    }
};
