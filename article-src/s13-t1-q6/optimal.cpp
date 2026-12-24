struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    vector<int> inorderTraversal(TreeNode* root) {
        vector<int> res;
        dfs(root, res);
        return res;
    }

    // order: Left → Root → Right
    void dfs(TreeNode* node, vector<int>& res) {
        // Step 1: null pe ruk jao
        if (!node) return;

        // Step 2
        dfs(node->left, res);   // left subtree

        // Step 3
        res.push_back(node->val);   // root process

        // Step 4
        dfs(node->right, res);   // right subtree
    }
};
