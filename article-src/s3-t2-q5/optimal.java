import java.util.*;

class Solution {
    public List<Integer> maxSubArrayElements(int[] nums) {
        long sum = 0, maxi = Long.MIN_VALUE;

        int start = 0, ansStart = -1, ansEnd = -1;   // Step 1: current start + best ka start/end
        for (int i = 0; i < nums.length; i++) {
            if (sum == 0) start = i;   // sum 0 → naya subarray yahan se

            sum += nums[i];     // Step 2: Kadane: add
            if (sum > maxi) {   // naya best → uski range save (3..6)
                maxi = sum;
                ansStart = start;
                ansEnd = i;
            }

            if (sum < 0) sum = 0;   // negative → chhod do
        }

        List<Integer> res = new ArrayList<>();

        for (int i = ansStart; i <= ansEnd; i++) res.add(nums[i]);   // Step 3: best range ke elements nikalo
        return res;
    }
}
