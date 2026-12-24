struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    unordered_map<int, int> pos;
    int pi = 0;

    TreeNode* bstFromPreorder(vector<int>& preorder) {
        // Step 1: BST ka inorder = sorted preorder
        vector<int> in = preorder;
        sort(in.begin(), in.end());
        for (int i = 0; i < (int)in.size(); i++) pos[in[i]] = i;

        // Step 2: preorder + inorder se tree (pichhle step wala tarika)
        pi = 0;
        return build(preorder, 0, (int)in.size() - 1);
    }

    TreeNode* build(vector<int>& pre, int lo, int hi) {
        if (lo > hi) return nullptr;
        TreeNode* n = new TreeNode(pre[pi++]);   // agla preorder value = root
        int k = pos[n->val];
        n->left = build(pre, lo, k - 1);
        n->right = build(pre, k + 1, hi);
        return n;
    }
};
