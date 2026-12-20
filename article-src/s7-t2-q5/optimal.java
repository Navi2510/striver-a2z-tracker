import java.util.*;

class Solution {
    // number of ways to pick from arr[i..] so that sum + picked = k
    private int count(int i, int sum, int[] arr, int k) {
        if (sum > k) return 0;                                 // positives only: can't come back down
        if (i == arr.length) return sum == k ? 1 : 0;
        int pick = count(i + 1, sum + arr[i], arr, k);         // take arr[i]
        int notPick = count(i + 1, sum, arr, k);               // skip arr[i]
        return pick + notPick;
    }
    public int countSubsequences(int[] arr, int k) {
        return count(0, 0, arr, k);
    }
}
