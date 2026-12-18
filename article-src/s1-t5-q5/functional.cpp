class Solution {
public:
    long long sumOfN(int n) {
        if (n == 0) return 0;             // base case
        return n + sumOfN(n - 1);         // n + (sum of 1..n-1)
    }
};
