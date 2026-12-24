struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    int maxPathSum(TreeNode* root) {
        if (!root) return INT_MIN;

        // Step 1: raasta jiska sabse ooncha node yahi hai = val + best down left + best down right
        int here = root->val + max(0, down(root->left)) + max(0, down(root->right));

        // Step 2: subtrees me bhi try karo
        return max(here, max(maxPathSum(root->left), maxPathSum(root->right)));
    }

    // node se neeche ek hi taraf jaata sabse bada sum
    int down(TreeNode* node) {
        if (!node) return 0;
        return node->val + max(0, max(down(node->left), down(node->right)));
    }
};
