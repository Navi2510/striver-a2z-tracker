class Solution {
public:
    vector<vector<int>> factorizeAll(vector<int>& queries) {
        vector<vector<int>> ans;
        for (int n : queries) {
            vector<int> f;
            for (int i = 2; (long long)i * i <= n; i++) {
                while (n % i == 0) { f.push_back(i); n /= i; }   // trial division
            }
            if (n > 1) f.push_back(n);
            ans.push_back(f);
        }
        return ans;
    }
};
