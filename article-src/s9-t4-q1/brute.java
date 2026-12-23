import java.util.*;

class Solution {
    public int[] maxSlidingWindow(int[] nums, int k) {
        int n = nums.length;
        int[] ans = new int[n - k + 1];

        for (int i = 0; i + k <= n; i++) {   // Step 1: har window
            int mx = nums[i];

            // Step 2: window scan karke max
            for (int j = i; j < i + k; j++) mx = Math.max(mx, nums[j]);
            ans[i] = mx;
        }

        return ans;
    }
}
