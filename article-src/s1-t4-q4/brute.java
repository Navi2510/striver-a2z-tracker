class Solution {
    public int gcd(int a, int b) {
        // Step 1: 1 to sabko divide karta hai
        int g = 1;

        for (int i = 1; i <= Math.min(a, b); i++) {   // Step 2: 1 se min(a,b) tak har number
            if (a % i == 0 && b % i == 0) {           // dono ko divide karta hai?
                g = i;                                // bada common divisor mila → update
            }
        }

        return g;   // Step 3
    }
}
