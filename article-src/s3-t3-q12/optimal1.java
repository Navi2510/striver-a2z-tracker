class Solution {
    public int maxProduct(int[] nums) {
        int n = nums.length;
        double pre = 1, suff = 1, ans = Double.NEGATIVE_INFINITY;
        for (int i = 0; i < n; i++) {
            if (pre == 0) pre = 1;   // Step 1: 0 array ko todta → fresh start
            if (suff == 0) suff = 1;

            pre *= nums[i];            // Step 2: left se product
            suff *= nums[n - 1 - i];   // right se product

            ans = Math.max(ans, Math.max(pre, suff));   // Step 3: dono me jo bada
        }

        return (int) ans;
    }
}
