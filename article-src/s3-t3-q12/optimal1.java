class Solution {
    public int maxProduct(int[] nums) {
        int n = nums.length;
        double pre = 1, suff = 1, ans = Double.NEGATIVE_INFINITY;   // double: avoids overflow in long runs
        for (int i = 0; i < n; i++) {
            if (pre == 0) pre = 1;                        // a 0 splits the array: restart
            if (suff == 0) suff = 1;
            pre *= nums[i];                               // product from the left
            suff *= nums[n - 1 - i];                      // product from the right
            ans = Math.max(ans, Math.max(pre, suff));
        }
        return (int) ans;
    }
}
