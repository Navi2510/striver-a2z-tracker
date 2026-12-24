struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    bool isSameTree(TreeNode* p, TreeNode* q) {
        // Step 1: dono null → same
        if (!p && !q) return true;

        // Step 2: ek hi null → alag
        if (!p || !q) return false;

        // Step 3: value same aur dono subtrees same
        return p->val == q->val && isSameTree(p->left, q->left) && isSameTree(p->right, q->right);
    }
};
