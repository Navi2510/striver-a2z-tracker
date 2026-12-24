struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    vector<int> minMax(TreeNode* root) {
        // Step 1: min = sabse left node
        TreeNode* n = root;
        while (n->left) n = n->left;
        int mn = n->val;

        // Step 2: max = sabse right node
        n = root;
        while (n->right) n = n->right;
        return {mn, n->val};
    }
};
