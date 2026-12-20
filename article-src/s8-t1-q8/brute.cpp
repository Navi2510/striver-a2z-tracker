class Solution {
public:
    int divide(int dividend, int divisor) {
        if (dividend == INT_MIN && divisor == -1) return INT_MAX;   // only overflow case
        bool neg = (dividend < 0) != (divisor < 0);
        long long n = llabs((long long)dividend), d = llabs((long long)divisor);
        long long q = 0, sum = 0;
        while (sum + d <= n) {                     // subtract d one time per step
            sum += d;
            q++;
        }
        return (int)(neg ? -q : q);
    }
};
