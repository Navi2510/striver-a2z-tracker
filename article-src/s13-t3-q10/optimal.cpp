struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    unordered_map<int, int> pos;

    TreeNode* buildTree(vector<int>& inorder, vector<int>& postorder) {
        // Step 1: inorder value → index
        for (int i = 0; i < (int)inorder.size(); i++) pos[inorder[i]] = i;
        return build(postorder, 0, inorder.size() - 1, 0, postorder.size() - 1);
    }

    TreeNode* build(vector<int>& post, int is, int ie, int ps, int pe) {
        if (ps > pe) return nullptr;

        // Step 2: root = postorder ka aakhri, inorder index map se
        TreeNode* root = new TreeNode(post[pe]);
        int k = pos[post[pe]];
        int leftSize = k - is;

        // Step 3: left aur right subtree
        root->left = build(post, is, k - 1, ps, ps + leftSize - 1);
        root->right = build(post, k + 1, ie, ps + leftSize, pe - 1);
        return root;
    }
};
