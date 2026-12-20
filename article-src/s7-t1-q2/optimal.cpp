class Solution {
public:
    double power(double x, long long n) {
        if (n == 0) return 1;                     // x^0 = 1
        double half = power(x, n / 2);            // x^(n/2), computed once
        if (n % 2 == 0) return half * half;       // even: x^n = (x^(n/2))^2
        return half * half * x;                   // odd: one extra x
    }
    double myPow(double x, int n) {
        long long N = n;
        if (N < 0) { x = 1 / x; N = -N; }         // x^-n = (1/x)^n
        return power(x, N);
    }
};
