class Solution {
public:
    int fib(int n) {
        if (n <= 1) return n;      // Step 1: chhote n seedha
        int prev2 = 0, prev = 1;   // F(0), F(1)

        for (int i = 2; i <= n; i++) {   // Step 2: 2 se n tak aage badho
            int cur = prev + prev2;      // F(i) = F(i-1) + F(i-2)

            prev2 = prev;   // Step 3: dono ko ek step aage khiskao
            prev = cur;
        }

        return prev;   // F(n)
    }
};
