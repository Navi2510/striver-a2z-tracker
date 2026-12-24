class Solution {
public:
    vector<vector<int>> insert(vector<vector<int>>& intervals, vector<int>& newInterval) {
        // Step 1: naya interval list me daalo aur start se sort
        vector<vector<int>> all = intervals;
        all.push_back(newInterval);
        sort(all.begin(), all.end());

        // Step 2: merge intervals jaisa hi merge
        vector<vector<int>> res;
        for (auto& cur : all) {
            if (res.empty() || res.back()[1] < cur[0]) {
                res.push_back(cur);   // overlap nahi
            } else {
                res.back()[1] = max(res.back()[1], cur[1]);   // overlap → end badhao
            }
        }
        return res;
    }
};
