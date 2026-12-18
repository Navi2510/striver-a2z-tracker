class Solution {
public:
    vector<vector<int>> merge(vector<vector<int>>& intervals) {
        int n = intervals.size();
        vector<vector<int>> arr = intervals;
        sort(arr.begin(), arr.end());
        vector<vector<int>> ans;
        for (int i = 0; i < n; i++) {
            int start = arr[i][0], end = arr[i][1];
            if (!ans.empty() && end <= ans.back()[1]) continue;   // already covered
            for (int j = i + 1; j < n; j++) {
                if (arr[j][0] <= end) end = max(end, arr[j][1]);  // overlaps: extend
                else break;
            }
            ans.push_back({start, end});
        }
        return ans;
    }
};
