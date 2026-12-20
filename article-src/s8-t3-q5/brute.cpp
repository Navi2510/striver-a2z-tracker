class Solution {
public:
    long long power(long long x, long long n) {    // x^n % 1e9+7
        const long long MOD = 1e9 + 7;
        long long ans = 1;
        x %= MOD;
        for (long long i = 0; i < n; i++) ans = ans * x % MOD;
        return ans;
    }
};
