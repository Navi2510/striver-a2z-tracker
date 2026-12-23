class Solution {
public:
    long long power(long long x, long long n) {
        const long long MOD = 1e9 + 7;
        long long ans = 1;

        x %= MOD;   // Step 1: x mod me

        while (n > 0) {                       // Step 2: n ke har bit pe
            if (n & 1) ans = ans * x % MOD;   // bit 1 → current x^(2^k) answer me
            x = x * x % MOD;                  // x^(2^k) → x^(2^(k+1))
            n >>= 1;                          // agla bit
        }

        return ans;
    }
};
