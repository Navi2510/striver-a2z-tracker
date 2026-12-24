class Solution {
public:
    int eraseOverlapIntervals(vector<vector<int>>& intervals) {
        int n = intervals.size();

        // Step 1: start se sort
        vector<vector<int>> a = intervals;
        sort(a.begin(), a.end());

        // Step 2: dp[i] = a[i] pe khatam hone wali sabse lambi non-overlapping chain
        vector<int> dp(n, 1);
        int best = 0;
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < i; j++) {
                if (a[j][1] <= a[i][0]) dp[i] = max(dp[i], dp[j] + 1);   // j ke baad i rakh sakte
            }
            best = max(best, dp[i]);
        }

        // Step 3: jo rakh nahi sakte unhe hatao
        return n - best;
    }
};
