class Solution {
public:
    int jump(vector<int>& nums) {
        int n = nums.size();
        vector<int> dp(n, INT_MAX);   // dp[i] = i tak min jumps
        dp[0] = 0;

        // Step 1: har index se aage ke index ko relax karo
        for (int i = 0; i < n; i++) {
            if (dp[i] == INT_MAX) continue;
            for (int j = i + 1; j <= min(n - 1, i + nums[i]); j++) {
                dp[j] = min(dp[j], dp[i] + 1);   // i se ek jump
            }
        }

        // Step 2: last index ke jumps
        return dp[n - 1];
    }
};
