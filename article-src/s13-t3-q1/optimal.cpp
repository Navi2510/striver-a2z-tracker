struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    vector<int> rootToNodePath(TreeNode* root, int x) {
        vector<int> path;
        dfs(root, x, path);
        return path;
    }

    bool dfs(TreeNode* node, int x, vector<int>& path) {
        // Step 1: null → yahan nahi mila
        if (!node) return false;

        // Step 2: raaste me daalo
        path.push_back(node->val);

        // Step 3: yahi target, ya left/right me mila → true
        if (node->val == x) return true;
        if (dfs(node->left, x, path) || dfs(node->right, x, path)) return true;

        // Step 4: kahin nahi mila → raaste se hatao (backtrack)
        path.pop_back();
        return false;
    }
};
