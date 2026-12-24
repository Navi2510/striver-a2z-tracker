class Solution {
public:
    vector<vector<int>> merge(vector<vector<int>>& intervals) {
        int n = intervals.size();

        // Step 1: start se sort
        vector<vector<int>> a = intervals;
        sort(a.begin(), a.end());
        vector<vector<int>> res;

        for (int i = 0; i < n; i++) {
            int s = a[i][0], e = a[i][1];

            // Step 2: pichhle merged ke andar hai → skip
            if (!res.empty() && e <= res.back()[1]) continue;

            // Step 3: aage ke saare overlapping dhoondo aur end badhao
            for (int j = i + 1; j < n; j++) {
                if (a[j][0] <= e) e = max(e, a[j][1]);
                else break;
            }
            res.push_back({s, e});
        }
        return res;
    }
};
