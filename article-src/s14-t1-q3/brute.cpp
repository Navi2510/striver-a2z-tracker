struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    vector<int> minMax(TreeNode* root) {
        // Step 1: har node dekho, min aur max update
        vector<int> ans = {INT_MAX, INT_MIN};
        dfs(root, ans);
        return ans;
    }

    void dfs(TreeNode* n, vector<int>& ans) {
        if (!n) return;
        ans[0] = min(ans[0], n->val);
        ans[1] = max(ans[1], n->val);
        dfs(n->left, ans);
        dfs(n->right, ans);
    }
};
