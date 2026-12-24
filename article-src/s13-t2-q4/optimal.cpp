struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    int best;

    int maxPathSum(TreeNode* root) {
        best = INT_MIN;
        down(root);
        return best;
    }

    int down(TreeNode* node) {
        // Step 1: null kuch nahi deta
        if (!node) return 0;

        // Step 2: dono taraf ka best; negative ho to 0 (mat lo)
        int l = max(0, down(node->left));
        int r = max(0, down(node->right));

        // Step 3: yahan mudne wala raasta → best update
        best = max(best, node->val + l + r);

        // Step 4: parent ko sirf ek taraf de sakte
        return node->val + max(l, r);
    }
};
