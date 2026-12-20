class Solution {
public:
    long long power(long long x, long long n) {    // iterative binary exponentiation
        const long long MOD = 1e9 + 7;
        long long ans = 1;
        x %= MOD;
        while (n > 0) {
            if (n & 1) ans = ans * x % MOD;        // this bit of n is 1 -> use current x^(2^k)
            x = x * x % MOD;                       // x^(2^k) -> x^(2^(k+1))
            n >>= 1;                               // next bit
        }
        return ans;
    }
};
