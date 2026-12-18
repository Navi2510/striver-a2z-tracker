class Solution {
public:
    long long factorial(int n) {
        long long fact = 1;
        for (int i = 2; i <= n; i++) {
            fact *= i;
        }
        return fact;
    }
};
