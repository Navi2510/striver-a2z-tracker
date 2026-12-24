struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    int countNodes(TreeNode* root) {
        // Step 1: null → 0
        if (!root) return 0;

        // Step 2: har node gino
        return 1 + countNodes(root->left) + countNodes(root->right);
    }
};
