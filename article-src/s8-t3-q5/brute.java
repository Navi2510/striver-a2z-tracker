import java.util.*;

class Solution {
    public long power(long x, long n) {            // x^n % 1e9+7
        final long MOD = 1_000_000_007L;
        long ans = 1;
        x %= MOD;
        for (long i = 0; i < n; i++) ans = ans * x % MOD;
        return ans;
    }
}
