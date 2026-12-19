class Solution {
public:
    int floorSqrt(long long n) {
        long long ans = 0;
        for (long long i = 1; i * i <= n; i++) {
            ans = i;                                  // i*i still fits under n
        }
        return (int) ans;
    }
};
