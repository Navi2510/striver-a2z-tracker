class Solution {
public:
    int countGoodNumbers(long long n) {
        const long long MOD = 1e9 + 7;
        long long ans = 1;

        for (long long i = 0; i < n; i++) {           // Step 1: har index
            ans = ans * (i % 2 == 0 ? 5 : 4) % MOD;   // even index → 5 choices, odd → 4 primes
        }

        return (int)ans;
    }
};
