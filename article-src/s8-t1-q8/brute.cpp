class Solution {
public:
    int divide(int dividend, int divisor) {
        if (dividend == INT_MIN && divisor == -1) return INT_MAX;   // sirf yahi overflow case

        bool neg = (dividend < 0) != (divisor < 0);   // Step 1: ek hi negative → answer negative
        // absolute values long me
        long long n = llabs((long long)dividend), d = llabs((long long)divisor);
        long long q = 0, sum = 0;

        while (sum + d <= n) {   // Step 2: jab tak fit ho d jodo
            sum += d;
            q++;   // ek baar aur
        }

        return (int)(neg ? -q : q);   // Step 3: sign lagao
    }
};
