class Solution {
public:
    long long factorial(int n) {
        long long fact = 1;   // Step 1: shuru 1 se

        for (int i = 2; i <= n; i++) {   // Step 2: 2 se n tak multiply
            fact *= i;                   // 1→2→6→24→120
        }

        return fact;
    }
};
