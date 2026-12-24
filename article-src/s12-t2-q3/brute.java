import java.util.*;

class Solution {
    public int jump(int[] nums) {
        int n = nums.length;
        int[] dp = new int[n];   // dp[i] = i tak min jumps
        Arrays.fill(dp, Integer.MAX_VALUE);
        dp[0] = 0;

        // Step 1: har index se aage ke index ko relax karo
        for (int i = 0; i < n; i++) {
            if (dp[i] == Integer.MAX_VALUE) continue;
            for (int j = i + 1; j <= Math.min(n - 1, i + nums[i]); j++) {
                dp[j] = Math.min(dp[j], dp[i] + 1);   // i se ek jump
            }
        }

        // Step 2: last index ke jumps
        return dp[n - 1];
    }
}
