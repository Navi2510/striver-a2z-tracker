import java.util.*;

class Solution {
    public List<Integer> maxSubArrayElements(int[] nums) {
        long sum = 0, maxi = Long.MIN_VALUE;
        int start = 0, ansStart = -1, ansEnd = -1;
        for (int i = 0; i < nums.length; i++) {
            if (sum == 0) start = i;                        // a new subarray starts here
            sum += nums[i];
            if (sum > maxi) {                               // record where the best one lies
                maxi = sum;
                ansStart = start;
                ansEnd = i;
            }
            if (sum < 0) sum = 0;
        }
        List<Integer> res = new ArrayList<>();
        for (int i = ansStart; i <= ansEnd; i++) res.add(nums[i]);
        return res;
    }
}
