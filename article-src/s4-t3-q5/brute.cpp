class Solution {
public:
    int median(vector<vector<int>>& mat) {
        vector<int> all;
        for (auto& row : mat) for (int v : row) all.push_back(v);   // flatten
        sort(all.begin(), all.end());
        return all[all.size() / 2];                   // n*m is odd
    }
};
