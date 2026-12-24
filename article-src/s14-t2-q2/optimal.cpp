struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    int floor(TreeNode* root, int x) {
        int ans = -1;
        while (root) {
            // Step 1: barabar mila → wahi floor
            if (root->val == x) return x;

            if (root->val < x) {
                // Step 2: ye candidate hai, aur bada dhoondo → right
                ans = root->val;
                root = root->right;
            } else {
                // Step 3: kaam ka nahi → left jao
                root = root->left;
            }
        }
        return ans;
    }
};
