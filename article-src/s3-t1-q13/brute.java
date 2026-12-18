class Solution {
    public int longestSubarray(int[] a, long k) {
        int n = a.length, len = 0;
        for (int i = 0; i < n; i++) {         // start of subarray
            long sum = 0;
            for (int j = i; j < n; j++) {     // end of subarray
                sum += a[j];                  // sum of a[i..j]
                if (sum == k) len = Math.max(len, j - i + 1);
            }
        }
        return len;
    }
}
