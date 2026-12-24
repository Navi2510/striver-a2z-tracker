struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    int widthOfBinaryTree(TreeNode* root) {
        if (!root) return 0;
        int best = 0;
        queue<pair<TreeNode*, long long>> q;
        q.push({root, 0});

        while (!q.empty()) {
            int size = q.size();
            long long mn = q.front().second;   // level ka pehla index
            long long first = 0, last = 0;

            for (int i = 0; i < size; i++) {
                auto [n, raw] = q.front();
                q.pop();

                // Step 1: index ko level ke pehle index se ghatao → chhota rahega
                long long idx = raw - mn;
                if (i == 0) first = idx;
                if (i == size - 1) last = idx;

                // Step 2: children ke index
                if (n->left) q.push({n->left, 2 * idx + 1});
                if (n->right) q.push({n->right, 2 * idx + 2});
            }

            // Step 3: width = last − first + 1
            best = max(best, (int)(last - first + 1));
        }
        return best;
    }
};
