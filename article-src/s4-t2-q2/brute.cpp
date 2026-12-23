class Solution {
    int power(long long i, int n, int m) {
        long long p = 1;
        for (int t = 0; t < n; t++) {
            p *= i;
            if (p > m) return 2;   // m cross → aage multiply mat karo (overflow)
        }

        return p == m ? 1 : 0;
    }

public:
    int nthRoot(int n, int m) {
        for (int i = 1; i <= m; i++) {   // Step 1: 1 se try
            int r = power(i, n, m);
            if (r == 1) return i;   // i^n == m → mila
            if (r == 2) break;      // i^n > m → aage sab bade
        }

        return -1;
    }
};
