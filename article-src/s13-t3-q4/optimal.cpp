struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    bool isSumProperty(TreeNode* root) {
        // Step 1: null ya leaf → property sahi
        if (!root || (!root->left && !root->right)) return true;

        // Step 2: children ka sum (missing child = 0)
        int sum = 0;
        if (root->left) sum += root->left->val;
        if (root->right) sum += root->right->val;

        // Step 3: yahan barabar ho aur dono subtrees me bhi
        return root->val == sum && isSumProperty(root->left) && isSumProperty(root->right);
    }
};
