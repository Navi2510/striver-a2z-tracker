class Solution {
public:
    int subarraySum(vector<int>& nums, int k) {
        int n = nums.size(), cnt = 0;

        for (int i = 0; i < n; i++) {   // Step 1: har start
            int sum = 0;
            for (int j = i; j < n; j++) {
                sum += nums[j];        // Step 2: extend: nums[i..j] ka sum
                if (sum == k) cnt++;   // k mila → count
            }
        }

        return cnt;
    }
};
