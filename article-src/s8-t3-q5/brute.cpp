class Solution {
public:
    long long power(long long x, long long n) {
        const long long MOD = 1e9 + 7;
        long long ans = 1;

        x %= MOD;   // Step 1: x ko mod me

        for (long long i = 0; i < n; i++) ans = ans * x % MOD;   // Step 2: n baar multiply
        return ans;
    }
};
