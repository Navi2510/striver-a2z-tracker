class Solution {
public:
    int totalFruit(vector<int>& fruits) {
        int n = fruits.size(), best = 0;

        for (int i = 0; i < n; i++) {   // Step 1: har start
            unordered_set<int> types;
            for (int j = i; j < n; j++) {
                types.insert(fruits[j]);

                if (types.size() > 2) break;   // Step 2: teesra type → stop
                best = max(best, j - i + 1);   // length update
            }
        }

        return best;
    }
};
