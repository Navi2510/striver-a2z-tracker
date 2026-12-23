class Solution {
    private void swapIfGreater(long[] a, long[] b, int i, int j) {
        int n = a.length;
        long x = i < n ? a[i] : b[i - n];   // i >= n matlab b[i - n] (dono ek array jaise)
        long y = j < n ? a[j] : b[j - n];
        if (x > y) {   // galat order → swap
            if (i < n)
                a[i] = y;
            else
                b[i - n] = y;
            if (j < n)
                a[j] = x;
            else
                b[j - n] = x;
        }
    }

    public void mergeArrays(long[] a, long[] b) {
        int n = a.length, m = b.length, len = n + m;

        int gap = (len / 2) + (len % 2);   // Step 1: gap = ceil(len / 2)
        while (gap > 0) {
            int left = 0, right = left + gap;

            while (right < len) {   // Step 2: gap door wale pairs compare
                swapIfGreater(a, b, left, right);
                left++;
                right++;
            }

            if (gap == 1) break;   // gap 1 wala pass last tha

            gap = (gap / 2) + (gap % 2);   // Step 3: gap = ceil(gap / 2)
        }
    }
}
