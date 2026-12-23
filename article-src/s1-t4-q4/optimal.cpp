class Solution {
public:
    int gcd(int a, int b) {
        while (a > 0 && b > 0) {   // Step 1: jab tak dono non-zero
            if (a > b)
                a = a % b;   // bade ko chhote se mod: gcd(18,12) → gcd(6,12)
            else
                b = b % a;   // 12 % 6 = 0 → gcd(6,0)
        }

        return a == 0 ? b : a;   // Step 2: jo 0 nahi wahi gcd
    }
};
