class Solution {
public:
    int maxProduct(vector<int>& nums) {
        int n = nums.size();
        double pre = 1, suff = 1, ans = -1e18;
        for (int i = 0; i < n; i++) {
            if (pre == 0) pre = 1;   // Step 1: 0 array ko todta → fresh start
            if (suff == 0) suff = 1;

            pre *= nums[i];            // Step 2: left se product
            suff *= nums[n - 1 - i];   // right se product

            ans = max(ans, max(pre, suff));   // Step 3: dono me jo bada
        }

        return (int)ans;
    }
};
