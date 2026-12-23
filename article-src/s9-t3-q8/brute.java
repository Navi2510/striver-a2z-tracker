import java.util.*;

class Solution {
    public long subArrayRanges(int[] nums) {
        long sum = 0;

        for (int i = 0; i < nums.length; i++) {   // Step 1: har start

            int mn = nums[i], mx = nums[i];   // Step 2: running min aur max
            for (int j = i; j < nums.length; j++) {
                mn = Math.min(mn, nums[j]);
                mx = Math.max(mx, nums[j]);
                sum += mx - mn;   // range jodo
            }
        }

        return sum;
    }
}
