class Solution {
public:
    bool isPrime(int x) {
        if (x < 2) return false;
        for (int i = 2; (long long)i * i <= x; i++) if (x % i == 0) return false;
        return true;
    }
    vector<int> primeFactors(int n) {
        vector<int> ans;
        for (int i = 2; i <= n; i++) {
            if (n % i == 0 && isPrime(i)) ans.push_back(i);   // a divisor that is prime
        }
        return ans;
    }
};
