class Solution {
public:
    vector<int> maxSubArrayElements(vector<int>& nums) {
        long long sum = 0, maxi = LLONG_MIN;
        int start = 0, ansStart = -1, ansEnd = -1;
        for (int i = 0; i < nums.size(); i++) {
            if (sum == 0) start = i;                        // a new subarray starts here
            sum += nums[i];
            if (sum > maxi) {                               // record where the best one lies
                maxi = sum;
                ansStart = start;
                ansEnd = i;
            }
            if (sum < 0) sum = 0;
        }
        return vector<int>(nums.begin() + ansStart, nums.begin() + ansEnd + 1);
    }
};
