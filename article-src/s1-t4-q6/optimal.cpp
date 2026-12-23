class Solution {
public:
    vector<int> divisors(int n) {
        vector<int> res;

        for (int i = 1; 1LL * i * i <= n; i++) {   // Step 1: sirf i*i <= n tak (36 ke liye i = 1..6)
            if (n % i == 0) {                      // i divisor hai
                res.push_back(i);

                if (n / i != i) res.push_back(n / i);   // Step 2: partner 36/i bhi add, par 6*6 me 6 do baar nahi
            }
        }

        sort(res.begin(), res.end());   // Step 3: pairs ulte order me aaye the, sort karo
        return res;
    }
};
