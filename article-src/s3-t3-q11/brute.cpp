class Solution {
public:
    int reversePairs(vector<int>& nums) {
        int n = nums.size(), cnt = 0;
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                if ((long long)nums[i] > 2LL * nums[j]) cnt++;   // 2 * nums[j] can overflow
            }
        }
        return cnt;
    }
};
