struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    int kthSmallest(TreeNode* root, int k) {
        // Step 1: inorder = sorted
        vector<int> vals;
        inorder(root, vals);

        // Step 2: k-th (1-based)
        return vals[k - 1];
    }

    void inorder(TreeNode* n, vector<int>& vals) {
        if (!n) return;
        inorder(n->left, vals);
        vals.push_back(n->val);
        inorder(n->right, vals);
    }
};
