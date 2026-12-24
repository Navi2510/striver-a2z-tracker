struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    bool isValidBST(TreeNode* root) {
        return check(root, LLONG_MIN, LLONG_MAX);
    }

    // node ki value (low, high) ke beech honi chahiye
    bool check(TreeNode* n, long long low, long long high) {
        // Step 1: null theek
        if (!n) return true;

        // Step 2: range se bahar → BST nahi
        if (n->val <= low || n->val >= high) return false;

        // Step 3: left me upper limit = n.val, right me lower limit = n.val
        return check(n->left, low, n->val) && check(n->right, n->val, high);
    }
};
