class Solution {
public:
    double myPow(double x, int n) {
        long long N = n;                          // long long: -2^31 can't be negated in int
        if (N < 0) { x = 1 / x; N = -N; }
        double ans = 1;
        for (long long i = 0; i < N; i++) ans *= x;   // multiply x, N times
        return ans;
    }
};
