struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    vector<int> rootToNodePath(TreeNode* root, int x) {
        vector<int> path;
        if (!root) return path;

        // Step 1: BFS se har node ka parent yaad rakho, target dhoondo
        unordered_map<TreeNode*, TreeNode*> parent;
        queue<TreeNode*> q;
        q.push(root);
        parent[root] = nullptr;
        TreeNode* target = nullptr;
        while (!q.empty()) {
            TreeNode* n = q.front();
            q.pop();
            if (n->val == x) target = n;
            for (TreeNode* c : {n->left, n->right}) {
                if (c) {
                    parent[c] = n;
                    q.push(c);
                }
            }
        }

        // Step 2: target se parent parent karke upar chalo
        for (TreeNode* cur = target; cur; cur = parent[cur]) path.push_back(cur->val);

        // Step 3: upar se neeche ka order chahiye → ulta
        reverse(path.begin(), path.end());
        return path;
    }
};
