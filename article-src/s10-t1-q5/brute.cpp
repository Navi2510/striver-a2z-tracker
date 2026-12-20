class Solution {
public:
    int numSubarraysWithSum(vector<int>& nums, int goal) {
        int n = nums.size(), cnt = 0;
        for (int i = 0; i < n; i++) {
            int sum = 0;
            for (int j = i; j < n; j++) {
                sum += nums[j];
                if (sum == goal) cnt++;
                else if (sum > goal) break;                // only 0/1: sum never comes down
            }
        }
        return cnt;
    }
};
