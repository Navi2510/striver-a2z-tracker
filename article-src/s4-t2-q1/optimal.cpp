class Solution {
public:
    int floorSqrt(long long n) {
        long long low = 1, high = n, ans = 0;   // Step 1: answer range 1..n

        while (low <= high) {   // Step 2: binary search
            long long mid = low + (high - low) / 2;
            if (mid <= n / mid) {   // mid*mid <= n (bina overflow)
                ans = mid;          // chalta → save, bada try karo
                low = mid + 1;
            } else {
                high = mid - 1;   // mid*mid bada → chhota chahiye
            }
        }

        return (int)ans;
    }
};
