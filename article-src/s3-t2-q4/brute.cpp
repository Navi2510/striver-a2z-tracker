class Solution {
public:
    int maxSubArray(vector<int>& nums) {
        int n = nums.size(), maxi = INT_MIN;

        for (int i = 0; i < n; i++) {   // Step 1: har start i

            for (int j = i; j < n; j++) {   // Step 2: har end j
                int sum = 0;

                for (int k = i; k <= j; k++) sum += nums[k];   // Step 3: nums[i..j] ka sum fresh
                maxi = max(maxi, sum);                         // best update
            }
        }

        return maxi;
    }
};
