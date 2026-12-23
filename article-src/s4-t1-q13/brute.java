class Solution {
    public int findPeakElement(int[] nums) {
        int n = nums.length;
        for (int i = 0; i < n; i++) {
            boolean leftOk = (i == 0) || nums[i - 1] < nums[i];        // Step 1: left neighbour chhota? (bahar = -infinity)
            boolean rightOk = (i == n - 1) || nums[i] > nums[i + 1];   // right neighbour chhota?

            if (leftOk && rightOk) return i;   // Step 2: dono chhote → peak
        }

        return -1;
    }
}
