import java.util.*;

class Solution {
    public boolean checkSubsequenceSum(int[] arr, int k) {
        int n = arr.length;
        for (int mask = 1; mask < (1 << n); mask++) {          // every non-empty subsequence
            int sum = 0;
            for (int i = 0; i < n; i++) if ((mask >> i & 1) == 1) sum += arr[i];
            if (sum == k) return true;
        }
        return false;
    }
}
