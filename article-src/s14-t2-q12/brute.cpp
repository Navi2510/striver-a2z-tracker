struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    int idx = 0;

    void recoverTree(TreeNode* root) {
        // Step 1: inorder values collect karo aur sort → sahi order
        vector<int> vals;
        collect(root, vals);
        sort(vals.begin(), vals.end());

        // Step 2: dobara inorder chalo aur sorted values wapas likho
        idx = 0;
        write(root, vals);
    }

    void collect(TreeNode* n, vector<int>& vals) {
        if (!n) return;
        collect(n->left, vals);
        vals.push_back(n->val);
        collect(n->right, vals);
    }

    void write(TreeNode* n, vector<int>& vals) {
        if (!n) return;
        write(n->left, vals);
        n->val = vals[idx++];
        write(n->right, vals);
    }
};
