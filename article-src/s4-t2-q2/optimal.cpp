class Solution {
    int check(long long mid, int n, int m) {
        long long p = 1;
        for (int t = 0; t < n; t++) {
            p *= mid;
            if (p > m) return 2;   // m cross → stop (overflow se bacho)
        }

        return p == m ? 1 : 0;
    }

public:
    int nthRoot(int n, int m) {
        int low = 1, high = m;   // Step 1: answer range 1..m
        while (low <= high) {
            int mid = low + (high - low) / 2;
            int r = check(mid, n, m);

            if (r == 1) return mid;   // Step 2: mid^n == m → mila
            if (r == 0)
                low = mid + 1;   // chhota → right
            else
                high = mid - 1;   // bada → left
        }

        return -1;
    }
};
