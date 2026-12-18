class Solution {
public:
    vector<int> findMissingRepeatingNumbers(vector<int>& a) {
        long long n = a.size();
        long long sn = n * (n + 1) / 2;                   // 1 + 2 + ... + n
        long long s2n = n * (n + 1) * (2 * n + 1) / 6;    // 1^2 + 2^2 + ... + n^2
        long long s = 0, s2 = 0;
        for (int v : a) {
            s += v;
            s2 += 1LL * v * v;
        }
        long long val1 = s - sn;                          // X - Y
        long long val2 = (s2 - s2n) / val1;               // X + Y   (because X^2 - Y^2 = (X - Y)(X + Y))
        long long x = (val1 + val2) / 2;                  // repeating
        long long y = x - val1;                           // missing
        return {(int)x, (int)y};
    }
};
