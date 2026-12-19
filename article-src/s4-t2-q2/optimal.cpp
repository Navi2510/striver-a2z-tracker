class Solution {
    // 1: mid^n == m, 0: mid^n < m, 2: mid^n > m
    int check(long long mid, int n, int m) {
        long long p = 1;
        for (int t = 0; t < n; t++) {
            p *= mid;
            if (p > m) return 2;                      // stop before overflow
        }
        return p == m ? 1 : 0;
    }
public:
    int nthRoot(int n, int m) {
        int low = 1, high = m;
        while (low <= high) {
            int mid = low + (high - low) / 2;
            int r = check(mid, n, m);
            if (r == 1) return mid;
            if (r == 0) low = mid + 1;                // too small
            else high = mid - 1;                      // too big
        }
        return -1;
    }
};
