struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Codec {
public:
    // Step 1: preorder me likho, null ke liye "#"
    string serialize(TreeNode* root) {
        string s;
        ser(root, s);
        return s;
    }

    void ser(TreeNode* n, string& s) {
        if (!n) {
            s += "#,";
            return;
        }
        s += to_string(n->val) + ",";
        ser(n->left, s);
        ser(n->right, s);
    }

    // Step 2: same preorder me padho → pehla token root, phir left, phir right
    TreeNode* deserialize(string data) {
        stringstream ss(data);
        return des(ss);
    }

    TreeNode* des(stringstream& ss) {
        string t;
        if (!getline(ss, t, ',') || t == "#") return nullptr;
        TreeNode* n = new TreeNode(stoi(t));
        n->left = des(ss);
        n->right = des(ss);
        return n;
    }
};
