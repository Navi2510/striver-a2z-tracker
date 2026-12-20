import java.util.*;

class Solution {
    public long power(long x, long n) {            // iterative binary exponentiation
        final long MOD = 1_000_000_007L;
        long ans = 1;
        x %= MOD;
        while (n > 0) {
            if ((n & 1) == 1) ans = ans * x % MOD; // this bit of n is 1 -> use current x^(2^k)
            x = x * x % MOD;                       // x^(2^k) -> x^(2^(k+1))
            n >>= 1;                               // next bit
        }
        return ans;
    }
}
