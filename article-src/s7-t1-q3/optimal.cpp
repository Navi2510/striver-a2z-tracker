class Solution {
public:
    const long long MOD = 1e9 + 7;
    long long power(long long x, long long n) {
        if (n == 0) return 1;               // fast power: base case
        long long half = power(x, n / 2);   // aadha power ek baar
        long long res = half * half % MOD;
        if (n % 2 == 1) res = res * x % MOD;   // odd → ek extra x
        return res;
    }

    int countGoodNumbers(long long n) {
        long long even = (n + 1) / 2;   // Step 1: even indices (0,2,..) = (n+1)/2
        long long odd = n / 2;          // odd indices = n/2

        return (int)(power(5, even) * power(4, odd) % MOD);   // Step 2: 5^even × 4^odd
    }
};
