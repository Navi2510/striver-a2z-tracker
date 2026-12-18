class Solution {
    public int maxSubArray(int[] nums) {
        int n = nums.length, maxi = Integer.MIN_VALUE;
        for (int i = 0; i < n; i++) {
            for (int j = i; j < n; j++) {
                int sum = 0;
                for (int k = i; k <= j; k++) sum += nums[k];   // sum of nums[i..j]
                maxi = Math.max(maxi, sum);
            }
        }
        return maxi;
    }
}
