import java.util.*;

class Solution {
    static final long MOD = 1_000_000_007L;
    private long power(long x, long n) {          // x^n % MOD by fast exponentiation
        if (n == 0) return 1;
        long half = power(x, n / 2);
        long res = half * half % MOD;
        if (n % 2 == 1) res = res * x % MOD;
        return res;
    }
    public int countGoodNumbers(long n) {
        long even = (n + 1) / 2;                  // indices 0, 2, 4, ...
        long odd = n / 2;                         // indices 1, 3, 5, ...
        return (int) (power(5, even) * power(4, odd) % MOD);
    }
}
