struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    vector<int> merge(TreeNode* root1, TreeNode* root2) {
        // Step 1: dono trees ki saari values ek list me
        vector<int> all;
        inorder(root1, all);
        inorder(root2, all);

        // Step 2: sort
        sort(all.begin(), all.end());
        return all;
    }
    void inorder(TreeNode* n, vector<int>& out) {
        if (!n) return;
        inorder(n->left, out);
        out.push_back(n->val);
        inorder(n->right, out);
    }
};
