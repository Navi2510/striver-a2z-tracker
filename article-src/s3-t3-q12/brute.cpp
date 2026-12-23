class Solution {
public:
    int maxProduct(vector<int>& nums) {
        int n = nums.size(), best = INT_MIN;

        for (int i = 0; i < n; i++) {   // Step 1: har start
            int prod = 1;
            for (int j = i; j < n; j++) {
                prod *= nums[j];          // Step 2: nums[i..j] ka product
                best = max(best, prod);   // best update
            }
        }

        return best;
    }
};
