import java.util.*;

class Solution {
    public int longestOnes(int[] nums, int k) {
        int l = 0, zeros = 0, best = 0;
        for (int r = 0; r < nums.length; r++) {
            if (nums[r] == 0) zeros++;
            if (zeros > k) {                               // slide by ONE: window never shrinks
                if (nums[l] == 0) zeros--;
                l++;
            }
            if (zeros <= k) best = Math.max(best, r - l + 1);
        }
        return best;
    }
}
