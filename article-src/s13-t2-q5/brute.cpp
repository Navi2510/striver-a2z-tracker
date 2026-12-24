struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    bool isSameTree(TreeNode* p, TreeNode* q) {
        // Step 1: dono ka preorder nulls ke saath string me
        string a, b;
        ser(p, a);
        ser(q, b);

        // Step 2: strings same → trees same
        return a == b;
    }

    void ser(TreeNode* node, string& s) {
        if (!node) {
            s += "#,";   // null bhi likho, warna shape kho jaati
            return;
        }
        s += to_string(node->val) + ",";
        ser(node->left, s);
        ser(node->right, s);
    }
};
