struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    bool isBalanced(TreeNode* root) {
        // Step 1: khaali tree balanced
        if (!root) return true;

        // Step 2: is node pe left aur right height ka farak
        int lh = height(root->left), rh = height(root->right);
        if (abs(lh - rh) > 1) return false;

        // Step 3: dono subtrees bhi balanced hone chahiye
        return isBalanced(root->left) && isBalanced(root->right);
    }

    int height(TreeNode* node) {
        if (!node) return 0;
        return 1 + max(height(node->left), height(node->right));
    }
};
