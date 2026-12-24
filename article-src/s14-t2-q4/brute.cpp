struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    TreeNode* deleteNode(TreeNode* root, int key) {
        // Step 1: inorder (sorted) me saari values, key chhod ke
        vector<int> vals;
        inorder(root, key, vals);

        // Step 2: sorted values se naya balanced BST
        return build(vals, 0, (int)vals.size() - 1);
    }

    void inorder(TreeNode* n, int key, vector<int>& vals) {
        if (!n) return;
        inorder(n->left, key, vals);
        if (n->val != key) vals.push_back(n->val);
        inorder(n->right, key, vals);
    }

    TreeNode* build(vector<int>& v, int lo, int hi) {
        if (lo > hi) return nullptr;
        int mid = (lo + hi) / 2;   // beech wala root
        TreeNode* n = new TreeNode(v[mid]);
        n->left = build(v, lo, mid - 1);
        n->right = build(v, mid + 1, hi);
        return n;
    }
};
