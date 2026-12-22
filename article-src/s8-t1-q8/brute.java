import java.util.*;

class Solution {
    public int divide(int dividend, int divisor) {
        if (dividend == Integer.MIN_VALUE && divisor == -1) return Integer.MAX_VALUE;   // sirf yahi overflow case
        boolean neg = (dividend < 0) != (divisor < 0);   // Step 1: ek hi negative → answer negative
        long n = Math.abs((long) dividend), d = Math.abs((long) divisor);   // absolute values long me
        long q = 0, sum = 0;
        while (sum + d <= n) {   // Step 2: jab tak fit ho d jodo
            sum += d;
            q++;   // ek baar aur
        }
        return (int) (neg ? -q : q);   // Step 3: sign lagao
    }
}
