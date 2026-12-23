import java.util.*;

class Solution {
    public int divide(int dividend, int divisor) {
        // sirf yahi overflow case
        if (dividend == Integer.MIN_VALUE && divisor == -1) return Integer.MAX_VALUE;

        boolean neg = (dividend < 0) != (divisor < 0);   // Step 1: ek hi negative → answer negative
        // absolute values long me
        long n = Math.abs((long) dividend), d = Math.abs((long) divisor);
        long q = 0;

        while (n >= d) {   // Step 2: jab tak d fit ho
            int cnt = 0;
            while (n >= (d << (cnt + 1))) cnt++;   // sabse bada d*2^cnt jo fit ho (22 me 12)
            q += 1L << cnt;                        // utne copies (4)
            n -= d << cnt;                         // ghatao: 22 → 10
        }

        return (int) (neg ? -q : q);   // Step 3: sign
    }
}
