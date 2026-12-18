class Solution {
public:
    int maxSubArray(vector<int>& nums) {
        long long sum = 0, maxi = LLONG_MIN;
        for (int x : nums) {
            sum += x;                                       // extend the current subarray
            maxi = max(maxi, sum);
            if (sum < 0) sum = 0;                           // a negative prefix only hurts: drop it
        }
        return (int)maxi;
    }
};
