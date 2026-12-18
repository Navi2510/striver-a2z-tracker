class Solution {
public:
    int gcd(int a, int b) {
        for (int i = min(a, b); i >= 1; i--) {         // try from the top
            if (a % i == 0 && b % i == 0) {
                return i;                              // first hit is the greatest
            }
        }
        return 1;
    }
};
