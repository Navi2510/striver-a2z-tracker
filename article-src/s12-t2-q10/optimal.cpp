class Solution {
public:
    vector<vector<int>> merge(vector<vector<int>>& intervals) {
        // Step 1: start se sort
        vector<vector<int>> a = intervals;
        sort(a.begin(), a.end());
        vector<vector<int>> res;

        // Step 2: ek pass → last se overlap ho to jodo, warna naya
        for (auto& cur : a) {
            if (res.empty() || res.back()[1] < cur[0]) {
                res.push_back(cur);
            } else {
                res.back()[1] = max(res.back()[1], cur[1]);
            }
        }
        return res;
    }
};
