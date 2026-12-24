struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    vector<int> bottomView(TreeNode* root) {
        vector<int> res;
        if (!root) return res;
        map<int, int> mp;   // col → aakhri dikhne wala

        // Step 1: BFS → neeche wale levels baad me aate
        queue<pair<TreeNode*, int>> q;
        q.push({root, 0});
        while (!q.empty()) {
            auto [n, col] = q.front();
            q.pop();

            // Step 2: har baar overwrite → aakhir me sabse neeche wala bachega
            mp[col] = n->val;

            if (n->left) q.push({n->left, col - 1});
            if (n->right) q.push({n->right, col + 1});
        }

        // Step 3: left se right
        for (auto& [col, v] : mp) res.push_back(v);
        return res;
    }
};
