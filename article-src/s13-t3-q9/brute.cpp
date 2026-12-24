struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    TreeNode* buildTree(vector<int>& preorder, vector<int>& inorder) {
        return build(preorder, 0, preorder.size() - 1, inorder, 0, inorder.size() - 1);
    }

    TreeNode* build(vector<int>& pre, int ps, int pe, vector<int>& in, int is, int ie) {
        if (ps > pe) return nullptr;

        // Step 1: preorder ka pehla = root
        TreeNode* root = new TreeNode(pre[ps]);

        // Step 2: inorder me root dhoondo (linear search)
        int k = is;
        while (in[k] != pre[ps]) k++;
        int leftSize = k - is;   // root ke left me kitne

        // Step 3: dono hisse alag se banao
        root->left = build(pre, ps + 1, ps + leftSize, in, is, k - 1);
        root->right = build(pre, ps + leftSize + 1, pe, in, k + 1, ie);
        return root;
    }
};
