struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    TreeNode* searchBST(TreeNode* root, int val) {
        // Step 1: null → nahi mila
        if (!root) return nullptr;

        // Step 2: yahi hai?
        if (root->val == val) return root;

        // Step 3: BST property use kiye bina dono taraf dhoondo
        TreeNode* l = searchBST(root->left, val);
        return l ? l : searchBST(root->right, val);
    }
};
