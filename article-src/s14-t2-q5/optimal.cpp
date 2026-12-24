struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    int cnt = 0, ans = -1;

    int kthSmallest(TreeNode* root, int k) {
        cnt = 0;
        ans = -1;
        inorder(root, k);
        return ans;
    }

    void inorder(TreeNode* n, int k) {
        // Step 1: null ya answer mil chuka → ruko
        if (!n || ans != -1) return;

        // Step 2: left (chhote) pehle
        inorder(n->left, k);

        // Step 3: ye cnt-th chhota → k pe aate hi answer
        if (++cnt == k) {
            ans = n->val;
            return;
        }

        // Step 4: right
        inorder(n->right, k);
    }
};
