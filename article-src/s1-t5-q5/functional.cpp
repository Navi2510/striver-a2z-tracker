class Solution {
public:
    long long sumOfN(int n) {
        if (n == 0) return 0;   // Step 1: base case: sum(0) = 0

        return n + sumOfN(n - 1);   // Step 2: sum(3) = 3 + sum(2)
    }
};
