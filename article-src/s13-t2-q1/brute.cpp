struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    int maxDepth(TreeNode* root) {
        if (!root) return 0;

        // Step 1: level order chalao
        queue<TreeNode*> q;
        q.push(root);
        int levels = 0;

        while (!q.empty()) {
            // Step 2: ek poora level nikaalo
            int size = q.size();
            for (int i = 0; i < size; i++) {
                TreeNode* node = q.front();
                q.pop();
                if (node->left) q.push(node->left);
                if (node->right) q.push(node->right);
            }

            // Step 3: har level pe +1
            levels++;
        }
        return levels;
    }
};
