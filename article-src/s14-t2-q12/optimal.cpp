struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    TreeNode *first = nullptr, *middle = nullptr, *last = nullptr, *prev = nullptr;

    void recoverTree(TreeNode* root) {
        first = middle = last = prev = nullptr;
        inorder(root);

        // Step 3: do galti mili → first aur last swap; ek mili (paas paas) → first aur middle
        if (last) swap(first->val, last->val);
        else swap(first->val, middle->val);
    }

    void inorder(TreeNode* n) {
        if (!n) return;
        inorder(n->left);

        // Step 1: sorted order toota (prev > n)
        if (prev && prev->val > n->val) {
            if (!first) {
                // Step 2a: pehli galti → prev galat jagah, n ko bhi yaad rakho
                first = prev;
                middle = n;
            } else {
                // Step 2b: dusri galti → n galat jagah
                last = n;
            }
        }
        prev = n;

        inorder(n->right);
    }
};
