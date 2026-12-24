struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    TreeNode* lowestCommonAncestor(TreeNode* root, TreeNode* p, TreeNode* q) {
        // Step 1: root se p aur root se q ke raaste
        vector<TreeNode*> a, b;
        path(root, p, a);
        path(root, q, b);

        // Step 2: dono raaste jab tak same, aage badho; aakhri common = LCA
        TreeNode* lca = nullptr;
        for (size_t i = 0; i < a.size() && i < b.size() && a[i] == b[i]; i++) lca = a[i];
        return lca;
    }

    bool path(TreeNode* node, TreeNode* t, vector<TreeNode*>& out) {
        if (!node) return false;
        out.push_back(node);
        if (node == t || path(node->left, t, out) || path(node->right, t, out)) return true;
        out.pop_back();
        return false;
    }
};
