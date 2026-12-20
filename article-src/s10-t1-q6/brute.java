import java.util.*;

class Solution {
    public int numberOfSubarrays(int[] nums, int k) {
        int n = nums.length, cnt = 0;
        for (int i = 0; i < n; i++) {
            int odd = 0;
            for (int j = i; j < n; j++) {
                odd += nums[j] % 2;                        // 1 if odd
                if (odd == k) cnt++;
                else if (odd > k) break;
            }
        }
        return cnt;
    }
}
