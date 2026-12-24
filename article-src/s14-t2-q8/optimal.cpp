struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    int i = 0;

    TreeNode* bstFromPreorder(vector<int>& preorder) {
        i = 0;
        return build(preorder, INT_MAX);
    }

    // bound = is subtree me allowed sabse badi value (exclusive)
    TreeNode* build(vector<int>& pre, int bound) {
        // Step 1: values khatam ya agla value bound se bada → ye subtree khatam
        if (i == (int)pre.size() || pre[i] > bound) return nullptr;

        // Step 2: agla value = is subtree ka root
        TreeNode* root = new TreeNode(pre[i++]);

        // Step 3: left me bound = root.val, right me wahi purana bound
        root->left = build(pre, root->val);
        root->right = build(pre, bound);
        return root;
    }
};
