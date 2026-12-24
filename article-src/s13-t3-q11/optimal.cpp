struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Codec {
public:
    // Step 1: level order, null bhi "#" likho
    string serialize(TreeNode* root) {
        if (!root) return "";
        string s;
        queue<TreeNode*> q;
        q.push(root);
        while (!q.empty()) {
            TreeNode* n = q.front();
            q.pop();
            if (!n) {
                s += "#,";
                continue;
            }
            s += to_string(n->val) + ",";
            q.push(n->left);   // null bhi queue me (marker ke liye)
            q.push(n->right);
        }
        return s;
    }

    // Step 2: same level order me wapas jodo; har node ke liye agle do tokens = children
    TreeNode* deserialize(string data) {
        if (data.empty()) return nullptr;
        vector<string> t;
        stringstream ss(data);
        string x;
        while (getline(ss, x, ',')) t.push_back(x);
        TreeNode* root = new TreeNode(stoi(t[0]));
        queue<TreeNode*> q;
        q.push(root);
        size_t i = 1;
        while (!q.empty() && i < t.size()) {
            TreeNode* n = q.front();
            q.pop();
            if (t[i] != "#") {
                n->left = new TreeNode(stoi(t[i]));
                q.push(n->left);
            }
            i++;
            if (i < t.size() && t[i] != "#") {
                n->right = new TreeNode(stoi(t[i]));
                q.push(n->right);
            }
            i++;
        }
        return root;
    }
};
