struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    bool isSymmetric(TreeNode* root) {
        // Step 1: level order, nulls ko bhi jagah do
        vector<TreeNode*> level = {root};

        while (!level.empty()) {
            // Step 2: level palindrome hai? (null = null, values same)
            for (int i = 0, j = level.size() - 1; i < j; i++, j--) {
                TreeNode* a = level[i];
                TreeNode* b = level[j];
                if (!a && !b) continue;
                if (!a || !b || a->val != b->val) return false;
            }

            // Step 3: agla level (null ke children nahi)
            vector<TreeNode*> next;
            for (TreeNode* n : level) {
                if (n) {
                    next.push_back(n->left);
                    next.push_back(n->right);
                }
            }
            level = next;
        }
        return true;
    }
};
