import java.util.*;

class Solution {
    public int subarraysWithKDistinct(int[] nums, int k) {
        int n = nums.length, cnt = 0;

        for (int i = 0; i < n; i++) {   // Step 1: har start
            Map<Integer, Integer> freq = new HashMap<>();
            for (int j = i; j < n; j++) {
                freq.merge(nums[j], 1, Integer::sum);

                if (freq.size() == k)

                    cnt++;   // Step 2: exactly k distinct → count
                else if (freq.size() > k)
                    break;   // zyada → stop
            }
        }

        return cnt;
    }
}
