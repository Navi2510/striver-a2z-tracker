class Solution {
    public int floorSqrt(long n) {
        long ans = 0;

        for (long i = 1; i * i <= n; i++) {   // Step 1: i*i <= n tak badhao
            ans = i;                          // abhi tak ka valid root
        }

        return (int) ans;
    }
}
