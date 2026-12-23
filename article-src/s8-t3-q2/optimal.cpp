class Solution {
public:
    vector<int> divisors(int n) {
        vector<int> small, big;

        for (int i = 1; (long long)i * i <= n; i++) {   // Step 1: sirf √n tak
            if (n % i == 0) {
                small.push_back(i);   // chhota divisor (≤ √n)

                if (i != n / i) big.push_back(n / i);   // Step 2: partner n/i (6*6 me ek hi baar)
            }
        }

        reverse(big.begin(), big.end());   // Step 3: partners ulte aaye the → reverse karke jodo
        small.insert(small.end(), big.begin(), big.end());
        return small;
    }
};
