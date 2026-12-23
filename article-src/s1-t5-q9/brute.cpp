class Solution {
public:
    int fib(int n) {
        if (n <= 1) return n;   // Step 1: base case: F(0)=0, F(1)=1

        return fib(n - 1) + fib(n - 2);   // Step 2: do calls → same values baar baar banti (2^n)
    }
};
