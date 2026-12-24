struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    vector<vector<int>> verticalTraversal(TreeNode* root) {
        // col → (row → values sorted)
        map<int, map<int, multiset<int>>> mp;

        // Step 1: BFS me (node, row, col)
        queue<tuple<TreeNode*, int, int>> q;
        q.push({root, 0, 0});
        while (!q.empty()) {
            auto [n, row, col] = q.front();
            q.pop();

            // Step 2: map me sahi col aur row pe daalo
            mp[col][row].insert(n->val);

            if (n->left) q.push({n->left, row + 1, col - 1});
            if (n->right) q.push({n->right, row + 1, col + 1});
        }

        // Step 3: col order me, har col me row order me, har row me chhote se bade
        vector<vector<int>> res;
        for (auto& [col, rows] : mp) {
            vector<int> colList;
            for (auto& [row, vals] : rows) colList.insert(colList.end(), vals.begin(), vals.end());
            res.push_back(colList);
        }
        return res;
    }
};
