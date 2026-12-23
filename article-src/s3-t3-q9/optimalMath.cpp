class Solution {
public:
    vector<int> findMissingRepeatingNumbers(vector<int>& a) {
        long long n = a.size();

        long long sn = n * (n + 1) / 2;                  // Step 1: expected sum = 15
        long long s2n = n * (n + 1) * (2 * n + 1) / 6;   // expected squares ka sum = 55
        long long s = 0, s2 = 0;
        for (int v : a) {
            s += v;   // Step 2: actual sum aur squares
            s2 += 1LL * v * v;
        }

        long long val1 = s - sn;              // Step 3: X - Y = 14 - 15 = -1
        long long val2 = (s2 - s2n) / val1;   // X + Y = (48 - 55) / (-1) = 7, kyunki X²-Y² = (X-Y)(X+Y)

        long long x = (val1 + val2) / 2;   // Step 4: X = (-1 + 7)/2 = 3
        long long y = x - val1;            // Y = X - (X-Y) = 4
        return {(int)x, (int)y};
    }
};
