class Solution {
public:
    vector<vector<int>> factorizeAll(vector<int>& queries) {
        int mx = 2;
        for (int n : queries) mx = max(mx, n);
        vector<int> spf(mx + 1);                   // smallest prime factor of every number
        for (int i = 2; i <= mx; i++) spf[i] = i;
        for (int i = 2; (long long)i * i <= mx; i++) {
            if (spf[i] == i) {                     // i is prime
                for (int j = i * i; j <= mx; j += i)
                    if (spf[j] == j) spf[j] = i;   // first prime to reach j is its smallest
            }
        }
        vector<vector<int>> ans;
        for (int n : queries) {
            vector<int> f;
            while (n > 1) {                        // each step divides by a prime: O(log n)
                f.push_back(spf[n]);
                n /= spf[n];
            }
            ans.push_back(f);
        }
        return ans;
    }
};
