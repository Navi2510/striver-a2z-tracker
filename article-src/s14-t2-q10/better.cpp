struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    vector<int> merge(TreeNode* root1, TreeNode* root2) {
        // Step 1: dono ke inorder (dono already sorted)
        vector<int> a, b;
        inorder(root1, a);
        inorder(root2, b);

        // Step 2: do sorted lists ka merge
        vector<int> res;
        size_t i = 0, j = 0;
        while (i < a.size() || j < b.size()) {
            if (j == b.size() || (i < a.size() && a[i] <= b[j])) res.push_back(a[i++]);
            else res.push_back(b[j++]);
        }
        return res;
    }
    void inorder(TreeNode* n, vector<int>& out) {
        if (!n) return;
        inorder(n->left, out);
        out.push_back(n->val);
        inorder(n->right, out);
    }
};
