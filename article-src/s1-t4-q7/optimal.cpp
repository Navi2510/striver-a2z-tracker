class Solution {
public:
    bool isPrime(int n) {
        if (n < 2) return false;
        for (int i = 2; 1LL * i * i <= n; i++) {       // a factor pair has one side <= sqrt(n)
            if (n % i == 0) return false;
        }
        return true;
    }
};
