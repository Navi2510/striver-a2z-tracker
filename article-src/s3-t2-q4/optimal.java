class Solution {
    public int maxSubArray(int[] nums) {
        long sum = 0, maxi = Long.MIN_VALUE;
        for (int x : nums) {
            sum += x;                                       // extend the current subarray
            maxi = Math.max(maxi, sum);
            if (sum < 0) sum = 0;                           // a negative prefix only hurts: drop it
        }
        return (int) maxi;
    }
}
