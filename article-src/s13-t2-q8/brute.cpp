struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    vector<vector<int>> verticalTraversal(TreeNode* root) {
        // Step 1: har node ka (col, row, val) collect karo
        vector<array<int, 3>> all;
        dfs(root, 0, 0, all);

        // Step 2: col, phir row, phir value se sort
        sort(all.begin(), all.end());

        // Step 3: same col wale ek list me
        vector<vector<int>> res;
        int prevCol = INT_MIN;
        for (auto& t : all) {
            if (t[0] != prevCol) {
                res.push_back({});
                prevCol = t[0];
            }
            res.back().push_back(t[2]);
        }
        return res;
    }

    void dfs(TreeNode* n, int row, int col, vector<array<int, 3>>& all) {
        if (!n) return;
        all.push_back({col, row, n->val});
        dfs(n->left, row + 1, col - 1, all);    // left → col − 1
        dfs(n->right, row + 1, col + 1, all);   // right → col + 1
    }
};
