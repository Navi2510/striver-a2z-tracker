struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    TreeNode* lowestCommonAncestor(TreeNode* root, TreeNode* p, TreeNode* q) {
        TreeNode* cur = root;
        while (cur) {
            // Step 1: dono chhote → LCA left me
            if (p->val < cur->val && q->val < cur->val) cur = cur->left;

            // Step 2: dono bade → LCA right me
            else if (p->val > cur->val && q->val > cur->val) cur = cur->right;

            // Step 3: raaste yahan alag hote (ya cur khud p/q) → yahi LCA
            else return cur;
        }
        return nullptr;
    }
};
