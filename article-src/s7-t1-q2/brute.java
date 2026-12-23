import java.util.*;

class Solution {
    public double myPow(double x, int n) {
        long N = n;   // long: -2^31 ko int me negate nahi kar sakte

        if (N < 0) {   // Step 1: negative → x = 1/x, n positive
            x = 1 / x;
            N = -N;
        }

        double ans = 1;

        for (long i = 0; i < N; i++) ans *= x;   // Step 2: x ko N baar multiply
        return ans;
    }
}
