class Solution {
public:
    int maxSubArray(vector<int>& nums) {
        int n = nums.size(), maxi = INT_MIN;

        for (int i = 0; i < n; i++) {   // Step 1: har start i
            int sum = 0;                // naye start pe sum 0
            for (int j = i; j < n; j++) {
                sum += nums[j];          // Step 2: ek element add karke extend
                maxi = max(maxi, sum);   // best update
            }
        }

        return maxi;
    }
};
