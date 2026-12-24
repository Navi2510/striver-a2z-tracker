struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    vector<int> predSucc(TreeNode* root, int key) {
        // Step 1: inorder = sorted
        vector<int> vals;
        inorder(root, vals);

        // Step 2: key se chhota aakhri = predecessor, key se bada pehla = successor
        int pred = -1, succ = -1;
        for (int v : vals) {
            if (v < key) pred = v;
            else if (v > key && succ == -1) succ = v;
        }
        return {pred, succ};
    }

    void inorder(TreeNode* n, vector<int>& vals) {
        if (!n) return;
        inorder(n->left, vals);
        vals.push_back(n->val);
        inorder(n->right, vals);
    }
};
