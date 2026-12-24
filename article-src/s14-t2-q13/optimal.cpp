struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    int best = 0;

    int largestBst(TreeNode* root) {
        best = 0;
        solve(root);
        return best;
    }

    // returns {min, max, size}; size = -1 matlab BST nahi
    array<int, 3> solve(TreeNode* n) {
        // Step 1: null → khaali BST (min = +inf, max = -inf taaki parent ka check pass ho)
        if (!n) return {INT_MAX, INT_MIN, 0};

        auto l = solve(n->left);
        auto r = solve(n->right);

        // Step 2: dono BST aur left.max < n < right.min → ye bhi BST
        if (l[2] != -1 && r[2] != -1 && l[1] < n->val && n->val < r[0]) {
            int size = l[2] + r[2] + 1;
            best = max(best, size);
            return {min(l[0], n->val), max(r[1], n->val), size};
        }

        // Step 3: warna ye (aur iske upar wale) BST nahi
        return {0, 0, -1};
    }
};
