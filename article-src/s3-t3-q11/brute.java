class Solution {
    public int reversePairs(int[] nums) {
        int n = nums.length, cnt = 0;

        for (int i = 0; i < n; i++) {   // Step 1: har pair
            for (int j = i + 1; j < n; j++) {
                if ((long) nums[i] > 2L * nums[j]) cnt++;   // nums[i] > 2*nums[j]? (long: overflow se bacho)
            }
        }

        return cnt;
    }
}
