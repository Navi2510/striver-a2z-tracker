class Solution {
public:
    vector<vector<int>> merge(vector<vector<int>>& intervals) {
        int n = intervals.size();
        vector<vector<int>> arr = intervals;

        sort(arr.begin(), arr.end());   // Step 1: start se sort
        vector<vector<int>> ans;
        for (int i = 0; i < n; i++) {
            int start = arr[i][0], end = arr[i][1];               // Step 2: is interval se naya merge shuru
            if (!ans.empty() && end <= ans.back()[1]) continue;   // pichhle merged me already covered → skip
            for (int j = i + 1; j < n; j++) {
                if (arr[j][0] <= end)
                    end = max(end, arr[j][1]);   // aage wala overlap → end badhao
                else
                    break;
            }

            ans.push_back({start, end});   // Step 3: merged interval save
        }

        return ans;
    }
};
