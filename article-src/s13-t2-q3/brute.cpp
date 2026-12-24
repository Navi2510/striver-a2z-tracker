struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    int diameterOfBinaryTree(TreeNode* root) {
        if (!root) return 0;

        // Step 1: is node se guzarne wala sabse lamba raasta = lh + rh (edges)
        int through = height(root->left) + height(root->right);

        // Step 2: ho sakta raasta root se na guzre → subtrees me bhi dekho
        int inLeft = diameterOfBinaryTree(root->left);
        int inRight = diameterOfBinaryTree(root->right);
        return max(through, max(inLeft, inRight));
    }

    int height(TreeNode* node) {
        if (!node) return 0;
        return 1 + max(height(node->left), height(node->right));
    }
};
