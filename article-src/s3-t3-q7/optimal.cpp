class Solution {
public:
    vector<vector<int>> merge(vector<vector<int>>& intervals) {
        vector<vector<int>> arr = intervals;
        sort(arr.begin(), arr.end());                     // by start
        vector<vector<int>> ans;
        for (auto& cur : arr) {
            if (ans.empty() || cur[0] > ans.back()[1]) {
                ans.push_back(cur);                       // no overlap: new interval
            } else {
                ans.back()[1] = max(ans.back()[1], cur[1]);   // overlap: extend the last one
            }
        }
        return ans;
    }
};
