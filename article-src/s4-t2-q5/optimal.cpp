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
        int low = 1, high = maxi, ans = -1;
        while (low <= high) {
            int mid = low + (high - low) / 2;
            int x = mid;
            if (divSum(nums, x) <= threshold) {
                ans = mid;                            // works: try a smaller value
                high = mid - 1;
            } else {
                low = mid + 1;                        // fails: need a bigger value
            }
        }
        return ans;
    }
};
