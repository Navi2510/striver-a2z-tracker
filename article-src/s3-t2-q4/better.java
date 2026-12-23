class Solution {
    public int maxSubArray(int[] nums) {
        int n = nums.length, maxi = Integer.MIN_VALUE;

        for (int i = 0; i < n; i++) {   // Step 1: har start i
            int sum = 0;                // naye start pe sum 0
            for (int j = i; j < n; j++) {
                sum += nums[j];               // Step 2: ek element add karke extend
                maxi = Math.max(maxi, sum);   // best update
            }
        }

        return maxi;
    }
}
