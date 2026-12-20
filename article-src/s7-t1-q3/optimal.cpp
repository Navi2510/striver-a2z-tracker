class Solution {
public:
    const long long MOD = 1e9 + 7;
    long long power(long long x, long long n) {   // x^n % MOD by fast exponentiation
        if (n == 0) return 1;
        long long half = power(x, n / 2);
        long long res = half * half % MOD;
        if (n % 2 == 1) res = res * x % MOD;
        return res;
    }
    int countGoodNumbers(long long n) {
        long long even = (n + 1) / 2;             // indices 0, 2, 4, ...
        long long odd = n / 2;                    // indices 1, 3, 5, ...
        return (int)(power(5, even) * power(4, odd) % MOD);
    }
};
