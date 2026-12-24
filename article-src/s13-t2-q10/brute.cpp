struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    vector<int> bottomView(TreeNode* root) {
        // col → {depth, value}; har col me sabse neeche wala
        map<int, pair<int, int>> mp;
        dfs(root, 0, 0, mp);

        // Step 3: left col se right col
        vector<int> res;
        for (auto& [col, v] : mp) res.push_back(v.second);
        return res;
    }

    void dfs(TreeNode* n, int depth, int col, map<int, pair<int, int>>& mp) {
        if (!n) return;

        // Step 1: neeche ya barabar depth → overwrite (same depth pe baad wala = right wala jeete)
        if (!mp.count(col) || depth >= mp[col].first) mp[col] = {depth, n->val};

        // Step 2: left phir right
        dfs(n->left, depth + 1, col - 1, mp);
        dfs(n->right, depth + 1, col + 1, mp);
    }
};
