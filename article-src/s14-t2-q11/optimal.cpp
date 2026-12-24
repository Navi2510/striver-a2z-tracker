struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    bool findTarget(TreeNode* root, int k) {
        // Step 1: do iterators: lo = chhote se bade (next), hi = bade se chhote (before)
        stack<TreeNode*> lo, hi;
        for (TreeNode* n = root; n; n = n->left) lo.push(n);
        for (TreeNode* n = root; n; n = n->right) hi.push(n);
        if (lo.empty()) return false;
        int i = next(lo), j = before(hi);

        // Step 2: two pointers jaisa, bas list ki jagah iterators
        while (i < j) {
            if (i + j == k) return true;
            if (i + j < k) i = next(lo);
            else j = before(hi);
        }
        return false;
    }

    int next(stack<TreeNode*>& s) {
        TreeNode* n = s.top();
        s.pop();
        for (TreeNode* c = n->right; c; c = c->left) s.push(c);   // right ki left chain
        return n->val;
    }

    int before(stack<TreeNode*>& s) {
        TreeNode* n = s.top();
        s.pop();
        for (TreeNode* c = n->left; c; c = c->right) s.push(c);   // left ki right chain
        return n->val;
    }
};
