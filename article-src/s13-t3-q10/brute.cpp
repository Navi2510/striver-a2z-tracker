struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    TreeNode* buildTree(vector<int>& inorder, vector<int>& postorder) {
        return build(inorder, 0, inorder.size() - 1, postorder, 0, postorder.size() - 1);
    }

    TreeNode* build(vector<int>& in, int is, int ie, vector<int>& post, int ps, int pe) {
        if (ps > pe) return nullptr;

        // Step 1: postorder ka aakhri = root
        TreeNode* root = new TreeNode(post[pe]);

        // Step 2: inorder me root dhoondo (linear search)
        int k = is;
        while (in[k] != post[pe]) k++;
        int leftSize = k - is;

        // Step 3: postorder me pehle leftSize = left subtree, phir right, phir root
        root->left = build(in, is, k - 1, post, ps, ps + leftSize - 1);
        root->right = build(in, k + 1, ie, post, ps + leftSize, pe - 1);
        return root;
    }
};
