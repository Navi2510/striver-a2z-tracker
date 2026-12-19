class Solution {
    // how many parts are needed if no part may exceed maxSum
    int parts(vector<int>& nums, int maxSum) {
        int cnt = 1;
        long long cur = 0;
        for (int v : nums) {
            if (cur + v <= maxSum) cur += v;          // fits in the current part
            else { cnt++; cur = v; }                 // open a new part
        }
        return cnt;
    }
public:
    int splitArray(vector<int>& nums, int k) {

        int maxi = 0, sum = 0;
        for (int v : nums) { maxi = max(maxi, v); sum += v; }
        int low = maxi, high = sum;
        while (low <= high) {
            int mid = low + (high - low) / 2;
            if (parts(nums, mid) > k) low = mid + 1; // limit too small: too many parts
            else high = mid - 1;                      // fits: try a smaller limit
        }
        return low;
    }
};
