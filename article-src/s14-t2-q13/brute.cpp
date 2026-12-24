struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    int largestBst(TreeNode* root) {
        if (!root) return 0;

        // Step 1: ye poora subtree BST hai → uska size hi answer
        if (isBST(root, LLONG_MIN, LLONG_MAX)) return size(root);

        // Step 2: warna dono subtrees me dhoondo
        return max(largestBst(root->left), largestBst(root->right));
    }

    bool isBST(TreeNode* n, long long lo, long long hi) {
        if (!n) return true;
        if (n->val <= lo || n->val >= hi) return false;
        return isBST(n->left, lo, n->val) && isBST(n->right, n->val, hi);
    }

    int size(TreeNode* n) {
        return !n ? 0 : 1 + size(n->left) + size(n->right);
    }
};
