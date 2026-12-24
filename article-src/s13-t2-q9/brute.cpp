struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    vector<int> topView(TreeNode* root) {
        // col → {depth, value}; har col me sabse upar wala
        map<int, pair<int, int>> mp;
        dfs(root, 0, 0, mp);

        // Step 3: left col se right col
        vector<int> res;
        for (auto& [col, v] : mp) res.push_back(v.second);
        return res;
    }

    void dfs(TreeNode* n, int depth, int col, map<int, pair<int, int>>& mp) {
        if (!n) return;

        // Step 1: is col me pehli baar, ya pehle wale se upar → rakh lo
        if (!mp.count(col) || depth < mp[col].first) mp[col] = {depth, n->val};

        // Step 2: left pehle (same depth pe left wala jeete)
        dfs(n->left, depth + 1, col - 1, mp);
        dfs(n->right, depth + 1, col + 1, mp);
    }
};
