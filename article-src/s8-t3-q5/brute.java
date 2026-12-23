import java.util.*;

class Solution {
    public long power(long x, long n) {
        final long MOD = 1_000_000_007L;
        long ans = 1;

        x %= MOD;   // Step 1: x ko mod me

        for (long i = 0; i < n; i++) ans = ans * x % MOD;   // Step 2: n baar multiply
        return ans;
    }
}
