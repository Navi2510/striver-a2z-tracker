class Solution {
    // treat a and b as one array of length n + m; index i >= n means b[i - n]
    private void swapIfGreater(long[] a, long[] b, int i, int j) {
        int n = a.length;
        long x = i < n ? a[i] : b[i - n];
        long y = j < n ? a[j] : b[j - n];
        if (x > y) {
            if (i < n) a[i] = y; else b[i - n] = y;
            if (j < n) a[j] = x; else b[j - n] = x;
        }
    }

    public void mergeArrays(long[] a, long[] b) {
        int n = a.length, m = b.length, len = n + m;
        int gap = (len / 2) + (len % 2);                  // ceil(len / 2)
        while (gap > 0) {
            int left = 0, right = left + gap;
            while (right < len) {
                swapIfGreater(a, b, left, right);
                left++;
                right++;
            }
            if (gap == 1) break;                          // the gap-1 pass was the last one
            gap = (gap / 2) + (gap % 2);                  // ceil(gap / 2)
        }
    }
}
