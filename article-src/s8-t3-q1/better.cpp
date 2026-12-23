class Solution {
public:
    vector<int> primeFactors(int n) {
        vector<int> ans;

        for (int i = 2; i <= n; i++) {   // Step 1: 2 se
            if (n % i == 0) {
                ans.push_back(i);   // bacha sabse chhota divisor hamesha prime

                while (n % i == 0) n /= i;   // Step 2: use poora hatao: 60 → 15
            }
        }

        return ans;
    }
};
