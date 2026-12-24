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

        // Step 1: har node ko heap jaisa index: left = 2i + 1, right = 2i + 2
        queue<pair<TreeNode*, unsigned long long>> q;
        q.push({root, 0});

        while (!q.empty()) {
            int size = q.size();
            unsigned long long first = 0, last = 0;
            for (int i = 0; i < size; i++) {
                auto [n, idx] = q.front();
                q.pop();

                // Step 2: level ka pehla aur aakhri index
                if (i == 0) first = idx;
                if (i == size - 1) last = idx;
                if (n->left) q.push({n->left, 2 * idx + 1});
                if (n->right) q.push({n->right, 2 * idx + 2});
            }

            // Step 3: width = last − first + 1 (deep tree me index overflow ho sakta!)
            best = max(best, (int)(last - first + 1));
        }
        return best;
    }
};
