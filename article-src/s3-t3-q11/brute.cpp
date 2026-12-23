class Solution {
public:
    int reversePairs(vector<int>& nums) {
        int n = nums.size(), cnt = 0;

        for (int i = 0; i < n; i++) {   // Step 1: har pair
            for (int j = i + 1; j < n; j++) {
                if ((long long)nums[i] > 2LL * nums[j]) cnt++;   // nums[i] > 2*nums[j]? (long: overflow se bacho)
            }
        }

        return cnt;
    }
};
