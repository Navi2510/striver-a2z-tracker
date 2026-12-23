import java.util.*;

class Solution {
    public int countGoodNumbers(long n) {
        long MOD = 1_000_000_007L, ans = 1;

        for (long i = 0; i < n; i++) {                // Step 1: har index
            ans = ans * (i % 2 == 0 ? 5 : 4) % MOD;   // even index → 5 choices, odd → 4 primes
        }

        return (int) ans;
    }
}
