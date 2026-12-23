import java.util.*;

class Solution {
    public int longestOnes(int[] nums, int k) {
        int n = nums.length, best = 0;

        for (int i = 0; i < n; i++) {   // Step 1: har start
            int zeros = 0;
            for (int j = i; j < n; j++) {
                if (nums[j] == 0) zeros++;   // zero gino

                if (zeros > k) break;               // Step 2: k se zyada zero → stop
                best = Math.max(best, j - i + 1);   // length update
            }
        }

        return best;
    }
}
