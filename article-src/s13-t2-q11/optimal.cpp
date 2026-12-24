struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    vector<int> rightSideView(TreeNode* root) {
        vector<int> res;
        dfs(root, 0, res);
        return res;
    }

    void dfs(TreeNode* node, int level, vector<int>& res) {
        if (!node) return;

        // Step 1: is level pe pehli baar aaye → yahi right se dikhega
        if (level == (int)res.size()) res.push_back(node->val);

        // Step 2: right pehle, phir left
        dfs(node->right, level + 1, res);
        dfs(node->left, level + 1, res);
    }
};
