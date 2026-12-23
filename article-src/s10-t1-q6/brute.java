import java.util.*;

class Solution {
    public int numberOfSubarrays(int[] nums, int k) {
        int n = nums.length, cnt = 0;

        for (int i = 0; i < n; i++) {   // Step 1: har start
            int odd = 0;
            for (int j = i; j < n; j++) {
                odd += nums[j] % 2;   // odd → +1

                if (odd == k)

                    cnt++;   // Step 2: exactly k
                else if (odd > k)
                    break;   // zyada → stop
            }
        }

        return cnt;
    }
}
