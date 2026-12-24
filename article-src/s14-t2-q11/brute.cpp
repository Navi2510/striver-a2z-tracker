struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    bool findTarget(TreeNode* root, int k) {
        // Step 1: inorder = sorted list
        vector<int> v;
        inorder(root, v);

        // Step 2: sorted list pe two pointers
        int i = 0, j = (int)v.size() - 1;
        while (i < j) {
            int sum = v[i] + v[j];
            if (sum == k) return true;
            if (sum < k) i++;   // sum chhota → bada chhota number lo
            else j--;           // sum bada → bada number chhoda
        }
        return false;
    }
    void inorder(TreeNode* n, vector<int>& out) {
        if (!n) return;
        inorder(n->left, out);
        out.push_back(n->val);
        inorder(n->right, out);
    }
};
