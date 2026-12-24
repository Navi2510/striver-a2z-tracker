struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    int best = 0;

    int diameterOfBinaryTree(TreeNode* root) {
        best = 0;
        height(root);
        return best;
    }

    int height(TreeNode* node) {
        // Step 1: null ki height 0
        if (!node) return 0;

        // Step 2: dono taraf ki height
        int lh = height(node->left);
        int rh = height(node->right);

        // Step 3: is node se guzarta raasta = lh + rh → best update
        best = max(best, lh + rh);

        // Step 4: parent ko apni height do
        return 1 + max(lh, rh);
    }
};
