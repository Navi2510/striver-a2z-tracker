import java.util.*;

class Solution {
    public int numSubarraysWithSum(int[] nums, int goal) {
        Map<Integer, Integer> seen = new HashMap<>();      // prefix sum -> how many times
        seen.put(0, 1);
        int prefix = 0, cnt = 0;
        for (int x : nums) {
            prefix += x;
            cnt += seen.getOrDefault(prefix - goal, 0);    // earlier prefixes that leave sum = goal
            seen.merge(prefix, 1, Integer::sum);
        }
        return cnt;
    }
}
