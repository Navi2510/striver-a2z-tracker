class Solution {
public:
    int floorSqrt(long long n) {
        long long low = 1, high = n, ans = 0;
        while (low <= high) {
            long long mid = low + (high - low) / 2;
            if (mid <= n / mid) {                     // same as mid*mid <= n, without overflow
                ans = mid;                            // possible answer, try bigger
                low = mid + 1;
            } else {
                high = mid - 1;
            }
        }
        return (int) ans;
    }
};
