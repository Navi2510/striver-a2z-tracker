import java.util.*;

class Solution {
    public int divide(int dividend, int divisor) {
        if (dividend == Integer.MIN_VALUE && divisor == -1) return Integer.MAX_VALUE;
        boolean neg = (dividend < 0) != (divisor < 0);
        long n = Math.abs((long) dividend), d = Math.abs((long) divisor);
        long q = 0;
        while (n >= d) {
            int cnt = 0;
            while (n >= (d << (cnt + 1))) cnt++;   // biggest d * 2^cnt that fits
            q += 1L << cnt;                        // that many copies of d
            n -= d << cnt;
        }
        return (int) (neg ? -q : q);
    }
}
