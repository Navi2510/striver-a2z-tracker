class Solution {
    public int maxLen(int[] arr) {
        int n = arr.length, maxi = 0;

        for (int i = 0; i < n; i++) {   // Step 1: har start
            int sum = 0;
            for (int j = i; j < n; j++) {
                sum += arr[j];                                    // Step 2: arr[i..j] ka sum
                if (sum == 0) maxi = Math.max(maxi, j - i + 1);   // 0 → length update
            }
        }

        return maxi;
    }
}
