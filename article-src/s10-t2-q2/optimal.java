import java.util.*;

class Solution {
    // subarrays with at most k distinct values
    private int atMost(int[] nums, int k) {
        Map<Integer, Integer> freq = new HashMap<>();
        int l = 0, cnt = 0;
        for (int r = 0; r < nums.length; r++) {
            freq.merge(nums[r], 1, Integer::sum);
            while (freq.size() > k) {
                freq.merge(nums[l], -1, Integer::sum);
                if (freq.get(nums[l]) == 0) freq.remove(nums[l]);
                l++;
            }
            cnt += r - l + 1;
        }
        return cnt;
    }
    public int subarraysWithKDistinct(int[] nums, int k) {
        return atMost(nums, k) - atMost(nums, k - 1);
    }
}
