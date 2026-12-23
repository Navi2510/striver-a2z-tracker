class Solution {
    public int longestSubarray(int[] a, long k) {
        int n = a.length;

        int left = 0, right = 0, maxLen = 0;   // Step 1: window [left..right]
        long sum = a[0];                       // window ka sum
        while (right < n) {
            while (left <= right && sum > k) {   // Step 2: sum zyada → left se hatao (positives hai isliye ghatega)
                sum -= a[left];
                left++;
            }

            if (sum == k) maxLen = Math.max(maxLen, right - left + 1);   // Step 3: exactly k → length check

            right++;                          // Step 4: window right badhao
            if (right < n) sum += a[right];   // naya element sum me
        }

        return maxLen;
    }
}
