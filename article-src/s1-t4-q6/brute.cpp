class Solution {
public:
    vector<int> divisors(int n) {
        vector<int> res;

        for (int i = 1; i <= n; i++) {   // Step 1: 1 se n tak har number

            if (n % i == 0) res.push_back(i);   // Step 2: divide karta hai to add
        }

        return res;
    }
};
