import java.util.*;

class Solution {
    public int countSubsequences(int[] arr, int k) {
        int n = arr.length, cnt = 0;

        for (int mask = 1; mask < (1 << n); mask++) {   // Step 1: har non-empty subsequence
            int sum = 0;
            // uska sum
            for (int i = 0; i < n; i++)
                if ((mask >> i & 1) == 1) sum += arr[i];

            if (sum == k) cnt++;   // Step 2: k → count
        }

        return cnt;
    }
}
