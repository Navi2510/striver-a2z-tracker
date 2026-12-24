struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    int minTime(TreeNode* root, int target) {
        // Step 1: parents yaad rakho aur target node dhoondo
        unordered_map<TreeNode*, TreeNode*> parent;
        TreeNode* start = nullptr;
        queue<TreeNode*> q;
        q.push(root);
        parent[root] = nullptr;
        while (!q.empty()) {
            TreeNode* n = q.front();
            q.pop();
            if (n->val == target) start = n;
            for (TreeNode* c : {n->left, n->right}) {
                if (c) {
                    parent[c] = n;
                    q.push(c);
                }
            }
        }

        // Step 2: aag start se har second ek ring failti (left, right, parent)
        unordered_set<TreeNode*> burnt;
        q.push(start);
        burnt.insert(start);
        int time = 0;
        while (!q.empty()) {
            int size = q.size();
            bool spread = false;
            for (int i = 0; i < size; i++) {
                TreeNode* n = q.front();
                q.pop();
                for (TreeNode* nb : {n->left, n->right, parent[n]}) {
                    if (nb && burnt.insert(nb).second) {
                        q.push(nb);
                        spread = true;
                    }
                }
            }

            // Step 3: is second me naya kuch jala → time++
            if (spread) time++;
        }
        return time;
    }
};
