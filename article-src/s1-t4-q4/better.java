class Solution {
    public int gcd(int a, int b) {
        for (int i = Math.min(a, b); i >= 1; i--) {   // Step 1: min(a,b) se neeche ki taraf

            if (a % i == 0 && b % i == 0) {   // Step 2: dono ko divide kare?
                return i;                     // pehla mila wahi sabse bada
            }
        }

        return 1;
    }
}
