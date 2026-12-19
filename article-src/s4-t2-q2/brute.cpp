class Solution {
    // returns 1 if i^n == m, 0 if smaller, 2 if bigger (stops early to avoid overflow)
    int power(long long i, int n, int m) {
        long long p = 1;
        for (int t = 0; t < n; t++) {
            p *= i;
            if (p > m) return 2;
        }
        return p == m ? 1 : 0;
    }
public:
    int nthRoot(int n, int m) {
        for (int i = 1; i <= m; i++) {
            int r = power(i, n, m);
            if (r == 1) return i;
            if (r == 2) break;                        // i^n already passed m
        }
        return -1;
    }
};
