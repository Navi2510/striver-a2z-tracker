struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    bool isValidBST(TreeNode* root) {
        if (!root) return true;

        // Step 1: left me sabse bada < root < right me sabse chhota
        if (root->left && maxOf(root->left) >= root->val) return false;
        if (root->right && minOf(root->right) <= root->val) return false;

        // Step 2: dono subtrees bhi BST
        return isValidBST(root->left) && isValidBST(root->right);
    }

    int maxOf(TreeNode* n) {
        if (!n) return INT_MIN;
        return max(n->val, max(maxOf(n->left), maxOf(n->right)));
    }

    int minOf(TreeNode* n) {
        if (!n) return INT_MAX;
        return min(n->val, min(minOf(n->left), minOf(n->right)));
    }
};
