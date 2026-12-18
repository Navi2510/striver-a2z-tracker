class Solution {
    public int maxProduct(int[] nums) {
        int n = nums.length, best = Integer.MIN_VALUE;
        for (int i = 0; i < n; i++) {
            int prod = 1;
            for (int j = i; j < n; j++) {
                prod *= nums[j];                          // product of nums[i..j]
                best = Math.max(best, prod);
            }
        }
        return best;
    }
}
