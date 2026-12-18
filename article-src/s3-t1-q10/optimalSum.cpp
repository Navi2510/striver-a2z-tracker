class Solution {
public:
    int missingNumber(vector<int>& a, int N) {
        long long expected = 1LL * N * (N + 1) / 2;   // 1 + 2 + ... + N
        long long actual = 0;
        for (int v : a) {
            actual += v;
        }
        return (int)(expected - actual);
    }
};
