struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    vector<vector<int>> levelOrder(TreeNode* root) {
        vector<vector<int>> res;
        if (!root) return res;

        // Step 1: queue me root
        queue<TreeNode*> q;
        q.push(root);

        while (!q.empty()) {
            // Step 2: abhi queue me jitne hain = ek poora level
            int size = q.size();
            vector<int> level;

            // Step 3: is level ke saare nikaalo, unke children daalo
            for (int i = 0; i < size; i++) {
                TreeNode* node = q.front();
                q.pop();
                level.push_back(node->val);
                if (node->left) q.push(node->left);
                if (node->right) q.push(node->right);
            }

            // Step 4: level answer me
            res.push_back(level);
        }
        return res;
    }
};
