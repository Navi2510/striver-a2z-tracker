struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    TreeNode* searchBST(TreeNode* root, int val) {
        // Step 1: jab tak node hai aur value nahi mili
        while (root && root->val != val) {
            // Step 2: chhota → left, bada → right (aadha tree chhoot gaya)
            root = val < root->val ? root->left : root->right;
        }

        // Step 3: mila ya null
        return root;
    }
};
