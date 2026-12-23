class Solution {
public:
    bool isPrime(int x) {
        if (x < 2) return false;
        // prime check √x tak
        for (int i = 2; (long long)i * i <= x; i++)
            if (x % i == 0) return false;
        return true;
    }

    vector<int> primeFactors(int n) {
        vector<int> ans;

        for (int i = 2; i <= n; i++) {   // Step 1: 2 se n tak

            if (n % i == 0 && isPrime(i)) ans.push_back(i);   // Step 2: divisor bhi aur prime bhi
        }

        return ans;
    }
};
