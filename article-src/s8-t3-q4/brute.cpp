class Solution {
public:
    vector<vector<int>> factorizeAll(vector<int>& queries) {
        vector<vector<int>> ans;

        for (int n : queries) {   // Step 1: har query
            vector<int> f;
            for (int i = 2; (long long)i * i <= n; i++) {
                while (n % i == 0) {   // Step 2: trial division: har factor jitni baar ho
                    f.push_back(i);
                    n /= i;
                }
            }

            if (n > 1) f.push_back(n);   // bacha bada prime
            ans.push_back(f);
        }

        return ans;
    }
};
