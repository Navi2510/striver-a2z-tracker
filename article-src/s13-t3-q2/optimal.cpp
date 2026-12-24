struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    TreeNode* lowestCommonAncestor(TreeNode* root, TreeNode* p, TreeNode* q) {
        // Step 1: null, ya p/q khud mil gaya → wahi upar bhejo
        if (!root || root == p || root == q) return root;

        // Step 2: dono taraf dhoondo
        TreeNode* left = lowestCommonAncestor(root->left, p, q);
        TreeNode* right = lowestCommonAncestor(root->right, p, q);

        // Step 3: dono taraf kuch mila → yahi LCA
        if (left && right) return root;

        // Step 4: warna jo mila wo upar bhejo
        return left ? left : right;
    }
};
