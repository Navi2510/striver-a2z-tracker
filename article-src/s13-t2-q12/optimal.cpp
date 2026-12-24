struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    bool isSymmetric(TreeNode* root) {
        return !root || mirror(root->left, root->right);
    }

    bool mirror(TreeNode* a, TreeNode* b) {
        // Step 1: dono null → mirror
        if (!a && !b) return true;

        // Step 2: ek null ya value alag → nahi
        if (!a || !b || a->val != b->val) return false;

        // Step 3: bahar wale (a.left, b.right) aur andar wale (a.right, b.left) mirror hon
        return mirror(a->left, b->right) && mirror(a->right, b->left);
    }
};
