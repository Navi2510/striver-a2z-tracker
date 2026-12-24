struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    vector<int> boundary(TreeNode* root) {
        vector<int> res;
        if (!root) return res;

        // Step 1: root (agar leaf nahi)
        if (!isLeaf(root)) res.push_back(root->val);

        // Step 2: left boundary upar se neeche (leaves chhod ke)
        TreeNode* cur = root->left;
        while (cur) {
            if (!isLeaf(cur)) res.push_back(cur->val);
            cur = cur->left ? cur->left : cur->right;
        }

        // Step 3: saari leaves left se right
        addLeaves(root, res);

        // Step 4: right boundary neeche se upar (leaves chhod ke)
        vector<int> tmp;
        cur = root->right;
        while (cur) {
            if (!isLeaf(cur)) tmp.push_back(cur->val);
            cur = cur->right ? cur->right : cur->left;
        }
        for (int i = tmp.size() - 1; i >= 0; i--) res.push_back(tmp[i]);
        return res;
    }

    bool isLeaf(TreeNode* n) {
        return !n->left && !n->right;
    }

    void addLeaves(TreeNode* n, vector<int>& res) {
        if (isLeaf(n)) {
            res.push_back(n->val);
            return;
        }
        if (n->left) addLeaves(n->left, res);
        if (n->right) addLeaves(n->right, res);
    }
};
