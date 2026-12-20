class Solution {
public:
    vector<int> primeFactors(int n) {
        vector<int> ans;
        for (int i = 2; i <= n; i++) {
            if (n % i == 0) {
                ans.push_back(i);                  // smallest divisor left is always prime
                while (n % i == 0) n /= i;         // remove it completely
            }
        }
        return ans;
    }
};
