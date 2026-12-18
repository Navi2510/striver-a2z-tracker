class Solution {
    public int gcd(int a, int b) {
        int g = 1;
        for (int i = 1; i <= Math.min(a, b); i++) {
            if (a % i == 0 && b % i == 0) {
                g = i;                                 // keeps the largest common divisor
            }
        }
        return g;
    }
}
