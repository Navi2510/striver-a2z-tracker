struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    void flatten(TreeNode* root) {
        // Step 1: preorder me saare nodes list me
        vector<TreeNode*> list;
        pre(root, list);

        // Step 2: list ke order me jodo: right = agla, left = null
        for (size_t i = 0; i + 1 < list.size(); i++) {
            list[i]->left = nullptr;
            list[i]->right = list[i + 1];
        }
        if (!list.empty()) list.back()->left = nullptr;
    }

    void pre(TreeNode* n, vector<TreeNode*>& list) {
        if (!n) return;
        list.push_back(n);
        pre(n->left, list);
        pre(n->right, list);
    }
};
