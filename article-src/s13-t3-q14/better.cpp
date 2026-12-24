struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    TreeNode* prev = nullptr;   // list me abhi tak bana hissa ka head

    void flatten(TreeNode* root) {
        // Step 1: ulta preorder (right, left, root) → list peeche se banti
        if (!root) return;
        flatten(root->right);
        flatten(root->left);

        // Step 2: root ko bane hue hisse ke aage jodo
        root->right = prev;
        root->left = nullptr;
        prev = root;
    }
};
