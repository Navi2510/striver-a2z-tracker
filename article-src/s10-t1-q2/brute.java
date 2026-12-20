import java.util.*;

class Solution {
    public int longestOnes(int[] nums, int k) {
        int n = nums.length, best = 0;
        for (int i = 0; i < n; i++) {
            int zeros = 0;
            for (int j = i; j < n; j++) {
                if (nums[j] == 0) zeros++;
                if (zeros > k) break;                      // can't flip more than k
                best = Math.max(best, j - i + 1);
            }
        }
        return best;
    }
}
