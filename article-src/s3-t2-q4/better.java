class Solution {
    public int maxSubArray(int[] nums) {
        int n = nums.length, maxi = Integer.MIN_VALUE;
        for (int i = 0; i < n; i++) {
            int sum = 0;
            for (int j = i; j < n; j++) {
                sum += nums[j];                             // extend nums[i..j-1] by one
                maxi = Math.max(maxi, sum);
            }
        }
        return maxi;
    }
}
