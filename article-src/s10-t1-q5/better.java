import java.util.*;

class Solution {
    public int numSubarraysWithSum(int[] nums, int goal) {
        Map<Integer, Integer> seen = new HashMap<>();

        seen.put(0, 1);   // Step 1: empty prefix
        int prefix = 0, cnt = 0;
        for (int x : nums) {
            prefix += x;                                  // Step 2: prefix sum
            cnt += seen.getOrDefault(prefix - goal, 0);   // pehle ke prefix = prefix - goal → utne subarrays

            seen.merge(prefix, 1, Integer::sum);   // Step 3: apna prefix count
        }

        return cnt;
    }
}
