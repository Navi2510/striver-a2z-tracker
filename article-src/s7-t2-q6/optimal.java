import java.util.*;

class Solution {
    private boolean solve(int i, int sum, int[] arr, int k) {
        if (sum == k && sum != 0) return true;          // base case: k mila
        if (i == arr.length || sum > k) return false;   // khatam / overshoot → false

        if (solve(i + 1, sum + arr[i], arr, k)) return true;   // Step 1: pick → chal gaya to turant true

        return solve(i + 1, sum, arr, k);   // Step 2: not pick
    }

    public boolean checkSubsequenceSum(int[] arr, int k) {
        return solve(0, 0, arr, k);
    }
}
