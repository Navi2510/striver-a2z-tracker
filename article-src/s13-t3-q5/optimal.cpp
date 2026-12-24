struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    vector<int> distanceK(TreeNode* root, TreeNode* target, int k) {
        // Step 1: har node ka parent → ab upar bhi ja sakte
        unordered_map<TreeNode*, TreeNode*> parent;
        markParents(root, nullptr, parent);

        // Step 2: target se BFS, teeno taraf (left, right, parent)
        queue<TreeNode*> q;
        unordered_set<TreeNode*> seen;
        q.push(target);
        seen.insert(target);
        int dist = 0;

        while (!q.empty() && dist < k) {
            int size = q.size();
            for (int i = 0; i < size; i++) {
                TreeNode* n = q.front();
                q.pop();
                for (TreeNode* nb : {n->left, n->right, parent[n]}) {
                    if (nb && seen.insert(nb).second) q.push(nb);   // pehli baar dekha
                }
            }
            dist++;   // ek ring aur door
        }

        // Step 3: queue me bache = exactly k door
        vector<int> res;
        while (!q.empty()) {
            res.push_back(q.front()->val);
            q.pop();
        }
        return res;
    }

    void markParents(TreeNode* n, TreeNode* p, unordered_map<TreeNode*, TreeNode*>& parent) {
        if (!n) return;
        parent[n] = p;
        markParents(n->left, n, parent);
        markParents(n->right, n, parent);
    }
};
