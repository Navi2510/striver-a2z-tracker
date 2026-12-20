class Solution {
public:
    int countPrimes(int n) {
        if (n < 3) return 0;
        vector<bool> composite(n, false);          // false = still possibly prime
        for (int i = 2; (long long)i * i < n; i++) {
            if (!composite[i]) {
                for (int j = i * i; j < n; j += i) composite[j] = true;   // cross out multiples
            }
        }
        int cnt = 0;
        for (int i = 2; i < n; i++) if (!composite[i]) cnt++;
        return cnt;
    }
};
