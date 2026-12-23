class Solution {
public:
    vector<vector<int>> factorizeAll(vector<int>& queries) {
        int mx = 2;   // Step 1: sabse bada query
        for (int n : queries) mx = max(mx, n);
        vector<int> spf(mx + 1);
        for (int i = 2; i <= mx; i++) spf[i] = i;   // shuru me har number ka spf khud
        for (int i = 2; (long long)i * i <= mx; i++) {
            if (spf[i] == i) {   // Step 2: sieve: i prime hai
                for (int j = i * i; j <= mx; j += i)
                    if (spf[j] == j) spf[j] = i;   // j tak pahunchne wala pehla prime = uska smallest
            }
        }

        vector<vector<int>> ans;
        for (int n : queries) {
            vector<int> f;

            while (n > 1) {   // Step 3: har query: spf se divide karte jao
                f.push_back(spf[n]);
                n /= spf[n];   // 12 → 6 → 3 → 1
            }

            ans.push_back(f);
        }

        return ans;
    }
};
