class Solution {
public:
    int divide(int dividend, int divisor) {
        if (dividend == INT_MIN && divisor == -1) return INT_MAX;
        bool neg = (dividend < 0) != (divisor < 0);
        long long n = llabs((long long)dividend), d = llabs((long long)divisor);
        long long q = 0;
        while (n >= d) {
            int cnt = 0;
            while (n >= (d << (cnt + 1))) cnt++;   // biggest d * 2^cnt that fits
            q += 1LL << cnt;                       // that many copies of d
            n -= d << cnt;
        }
        return (int)(neg ? -q : q);
    }
};
