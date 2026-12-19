class Solution {
    public int floorSqrt(long n) {
        long ans = 0;
        for (long i = 1; i * i <= n; i++) {
            ans = i;                                  // i*i still fits under n
        }
        return (int) ans;
    }
}
