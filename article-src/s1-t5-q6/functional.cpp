class Solution {
public:
    long long factorial(int n) {
        if (n <= 1) return 1;             // base case: 0! = 1! = 1
        return n * factorial(n - 1);      // n! = n * (n-1)!
    }
};
