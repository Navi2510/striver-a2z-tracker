class Solution {
public:
    int median(vector<vector<int>>& mat) {
        vector<int> all;

        for (auto& row : mat)

            for (int v : row) all.push_back(v);   // Step 1: flatten

        sort(all.begin(), all.end());   // Step 2: sort

        return all[all.size() / 2];   // Step 3: beech wala (n*m odd)
    }
};
