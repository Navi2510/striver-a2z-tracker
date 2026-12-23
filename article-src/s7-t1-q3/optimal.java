import java.util.*;

class Solution {
    static final long MOD = 1_000_000_007L;
    private long power(long x, long n) {
        if (n == 0) return 1;          // fast power: base case
        long half = power(x, n / 2);   // aadha power ek baar
        long res = half * half % MOD;
        if (n % 2 == 1) res = res * x % MOD;   // odd → ek extra x
        return res;
    }

    public int countGoodNumbers(long n) {
        long even = (n + 1) / 2;   // Step 1: even indices (0,2,..) = (n+1)/2
        long odd = n / 2;          // odd indices = n/2

        return (int) (power(5, even) * power(4, odd) % MOD);   // Step 2: 5^even × 4^odd
    }
}
