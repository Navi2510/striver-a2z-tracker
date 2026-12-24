struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    vector<int> predSucc(TreeNode* root, int key) {
        int pred = -1, succ = -1;

        // Step 1: successor → key se bada mila to candidate, aur chhota dhoondo (left)
        TreeNode* cur = root;
        while (cur) {
            if (cur->val > key) {
                succ = cur->val;
                cur = cur->left;
            } else {
                cur = cur->right;
            }
        }

        // Step 2: predecessor → key se chhota mila to candidate, aur bada dhoondo (right)
        cur = root;
        while (cur) {
            if (cur->val < key) {
                pred = cur->val;
                cur = cur->right;
            } else {
                cur = cur->left;
            }
        }
        return {pred, succ};
    }
};
