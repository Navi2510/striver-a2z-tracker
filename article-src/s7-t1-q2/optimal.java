import java.util.*;

class Solution {
    private double power(double x, long n) {
        if (n == 0) return 1;                 // base case: x^0 = 1
        double half = power(x, n / 2);        // x^(n/2) sirf ek baar
        if (n % 2 == 0) return half * half;   // even: (x^(n/2))^2
        return half * half * x;               // odd: ek extra x
    }

    public double myPow(double x, int n) {
        long N = n;    // Step 1: long me
        if (N < 0) {   // negative → (1/x)^n
            x = 1 / x;
            N = -N;
        }

        return power(x, N);   // Step 2
    }
}
