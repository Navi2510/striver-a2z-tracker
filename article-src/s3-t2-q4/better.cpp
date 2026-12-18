class Solution {
public:
    int maxSubArray(vector<int>& nums) {
        int n = nums.size(), maxi = INT_MIN;
        for (int i = 0; i < n; i++) {
            int sum = 0;
            for (int j = i; j < n; j++) {
                sum += nums[j];                             // extend nums[i..j-1] by one
                maxi = max(maxi, sum);
            }
        }
        return maxi;
    }
};
