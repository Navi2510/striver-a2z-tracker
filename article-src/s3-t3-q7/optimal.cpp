class Solution {
public:
    vector<vector<int>> merge(vector<vector<int>>& intervals) {
        vector<vector<int>> arr = intervals;

        sort(arr.begin(), arr.end());   // Step 1: start se sort
        vector<vector<int>> ans;
        for (auto& cur : arr) {
            if (ans.empty() || cur[0] > ans.back()[1]) {   // Step 2: last merged ke end se baad start → overlap nahi
                ans.push_back(cur);                        // naya interval
            } else {
                ans.back()[1] = max(ans.back()[1], cur[1]);   // overlap → last ka end badhao: max(3,6) = 6
            }
        }

        return ans;
    }
};
