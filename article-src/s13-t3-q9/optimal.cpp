struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    unordered_map<int, int> pos;

    TreeNode* buildTree(vector<int>& preorder, vector<int>& inorder) {
        // Step 1: inorder value → index, O(1) lookup ke liye
        for (int i = 0; i < (int)inorder.size(); i++) pos[inorder[i]] = i;
        return build(preorder, 0, preorder.size() - 1, 0, inorder.size() - 1);
    }

    TreeNode* build(vector<int>& pre, int ps, int pe, int is, int ie) {
        if (ps > pe) return nullptr;

        // Step 2: root = preorder ka pehla, inorder me uski jagah map se
        TreeNode* root = new TreeNode(pre[ps]);
        int k = pos[pre[ps]];
        int leftSize = k - is;

        // Step 3: left aur right subtree recursively
        root->left = build(pre, ps + 1, ps + leftSize, is, k - 1);
        root->right = build(pre, ps + leftSize + 1, pe, k + 1, ie);
        return root;
    }
};
