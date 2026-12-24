struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    TreeNode* bstFromPreorder(vector<int>& preorder) {
        // Step 1: pehla root
        TreeNode* root = new TreeNode(preorder[0]);

        // Step 2: baaki ek ek karke normal BST insert
        for (size_t i = 1; i < preorder.size(); i++) insert(root, preorder[i]);
        return root;
    }

    void insert(TreeNode* root, int v) {
        TreeNode* cur = root;
        while (true) {
            if (v < cur->val) {
                if (!cur->left) {
                    cur->left = new TreeNode(v);
                    return;
                }
                cur = cur->left;
            } else {
                if (!cur->right) {
                    cur->right = new TreeNode(v);
                    return;
                }
                cur = cur->right;
            }
        }
    }
};
