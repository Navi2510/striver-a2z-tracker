struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    int findCeil(TreeNode* root, int x) {
        // Step 1: inorder = sorted list
        vector<int> vals;
        inorder(root, vals);

        // Step 2: sorted list me ceil dhoondo
        int ans = -1;
        for (int v : vals) {
            if (v >= x) {
                ans = v;
                break;
            }   // pehla bada/barabar
        }
        return ans;
    }

    void inorder(TreeNode* n, vector<int>& vals) {
        if (!n) return;
        inorder(n->left, vals);
        vals.push_back(n->val);
        inorder(n->right, vals);
    }
};
