import java.util.*;

class Solution {
    public int eraseOverlapIntervals(int[][] intervals) {
        int n = intervals.length;

        // Step 1: start se sort
        int[][] a = intervals.clone();
        Arrays.sort(a, (x, y) -> x[0] - y[0]);

        // Step 2: dp[i] = a[i] pe khatam hone wali sabse lambi non-overlapping chain
        int[] dp = new int[n];
        int best = 0;
        for (int i = 0; i < n; i++) {
            dp[i] = 1;
            for (int j = 0; j < i; j++) {
                if (a[j][1] <= a[i][0]) dp[i] = Math.max(dp[i], dp[j] + 1);   // j ke baad i rakh sakte
            }
            best = Math.max(best, dp[i]);
        }

        // Step 3: jo rakh nahi sakte unhe hatao
        return n - best;
    }
}
