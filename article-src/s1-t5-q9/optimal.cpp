class Solution {
public:
    int fib(int n) {
        if (n <= 1) return n;
        int prev2 = 0, prev = 1;          // fib(i-2), fib(i-1)
        for (int i = 2; i <= n; i++) {
            int cur = prev + prev2;
            prev2 = prev;
            prev = cur;                   // slide the window forward
        }
        return prev;
    }
};
