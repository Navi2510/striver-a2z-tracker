class Solution {
public:
    int gcd(int a, int b) {
        while (a > 0 && b > 0) {
            if (a > b) a = a % b;                      // gcd(a, b) = gcd(a % b, b)
            else b = b % a;
        }
        return a == 0 ? b : a;                         // the non-zero one is the gcd
    }
};
