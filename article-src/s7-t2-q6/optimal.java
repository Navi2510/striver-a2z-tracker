import java.util.*;

class Solution {
    private boolean solve(int i, int sum, int[] arr, int k) {
        if (sum == k && sum != 0) return true;                 // found (non-empty because positives)
        if (i == arr.length || sum > k) return false;          // nothing left / overshoot
        if (solve(i + 1, sum + arr[i], arr, k)) return true;   // pick -> stop as soon as one works
        return solve(i + 1, sum, arr, k);                      // not pick
    }
    public boolean checkSubsequenceSum(int[] arr, int k) {
        return solve(0, 0, arr, k);
    }
}
