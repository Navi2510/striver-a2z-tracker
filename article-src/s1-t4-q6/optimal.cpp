class Solution {
public:
    vector<int> divisors(int n) {
        vector<int> res;
        for (int i = 1; 1LL * i * i <= n; i++) {       // i up to sqrt(n)
            if (n % i == 0) {
                res.push_back(i);
                if (n / i != i) res.push_back(n / i);  // the partner divisor
            }
        }
        sort(res.begin(), res.end());
        return res;
    }
};
