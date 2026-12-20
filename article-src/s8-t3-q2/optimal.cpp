class Solution {
public:
    vector<int> divisors(int n) {
        vector<int> small, big;
        for (int i = 1; (long long)i * i <= n; i++) {
            if (n % i == 0) {
                small.push_back(i);                // i <= sqrt(n)
                if (i != n / i) big.push_back(n / i);   // its partner >= sqrt(n)
            }
        }
        reverse(big.begin(), big.end());           // partners came out in decreasing order
        small.insert(small.end(), big.begin(), big.end());
        return small;
    }
};
