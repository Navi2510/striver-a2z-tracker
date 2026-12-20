import java.util.*;

class Solution {
    public int divide(int dividend, int divisor) {
        if (dividend == Integer.MIN_VALUE && divisor == -1) return Integer.MAX_VALUE;   // only overflow case
        boolean neg = (dividend < 0) != (divisor < 0);
        long n = Math.abs((long) dividend), d = Math.abs((long) divisor);
        long q = 0, sum = 0;
        while (sum + d <= n) {                     // subtract d one time per step
            sum += d;
            q++;
        }
        return (int) (neg ? -q : q);
    }
}
