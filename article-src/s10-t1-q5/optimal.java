import java.util.*;

class Solution {
    // number of subarrays with sum <= goal
    private int atMost(int[] nums, int goal) {
        if (goal < 0) return 0;
        int l = 0, sum = 0, cnt = 0;
        for (int r = 0; r < nums.length; r++) {
            sum += nums[r];
            while (sum > goal) sum -= nums[l++];           // shrink until valid
            cnt += r - l + 1;                              // every subarray ending at r inside the window
        }
        return cnt;
    }
    public int numSubarraysWithSum(int[] nums, int goal) {
        return atMost(nums, goal) - atMost(nums, goal - 1);   // exactly = atMost(g) - atMost(g-1)
    }
}
