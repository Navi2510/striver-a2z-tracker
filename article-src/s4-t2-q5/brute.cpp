class Solution {
    // sum of ceil(num / d)
    long long divSum(vector<int>& nums, int d) {
        long long sum = 0;
        for (int v : nums) sum += (v + (long long) d - 1) / d;
        return sum;
    }
public:
    int smallestDivisor(vector<int>& nums, int threshold) {
        int maxi = 0;
        for (int v : nums) maxi = max(maxi, v);
        for (int x = 1; x <= maxi; x++) {
            if (divSum(nums, x) <= threshold) return x;                       // first value that works
        }
        return -1;
    }
};
