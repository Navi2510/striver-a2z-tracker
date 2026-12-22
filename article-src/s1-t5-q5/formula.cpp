class Solution {
public:
    long long sumOfN(int n) {
        return 1LL * n * (n + 1) / 2;   // n(n+1)/2: 3*4/2 = 6 (long taaki overflow na ho)
    }
};
