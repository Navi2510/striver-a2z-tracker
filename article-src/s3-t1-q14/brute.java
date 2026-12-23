class Solution {
    public int longestSubarray(int[] a, long k) {
        int n = a.length, len = 0;

        for (int i = 0; i < n; i++) {   // Step 1: har start i
            long sum = 0;               // naye start pe sum 0

            for (int j = i; j < n; j++) {   // Step 2: end j aage badhao
                sum += a[j];                // a[i..j] ka sum

                if (sum == k) len = Math.max(len, j - i + 1);   // Step 3: k mila → length update
            }
        }

        return len;
    }
}
