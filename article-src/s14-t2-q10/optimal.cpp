struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    vector<int> merge(TreeNode* root1, TreeNode* root2) {
        vector<int> res;
        stack<TreeNode*> s1, s2;

        // Step 1: dono BST iterators shuru → left chain push
        pushLeft(root1, s1);
        pushLeft(root2, s2);

        while (!s1.empty() || !s2.empty()) {
            // Step 2: jiska top chhota, wahi agla sorted value
            stack<TreeNode*>& s = (s2.empty() || (!s1.empty() && s1.top()->val <= s2.top()->val)) ? s1 : s2;
            TreeNode* n = s.top();
            s.pop();
            res.push_back(n->val);

            // Step 3: us iterator ko aage badhao → right child ki left chain
            pushLeft(n->right, s);
        }
        return res;
    }

    void pushLeft(TreeNode* n, stack<TreeNode*>& s) {
        while (n) {
            s.push(n);
            n = n->left;
        }
    }
};
