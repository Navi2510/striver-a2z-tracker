import java.util.*;

class Solution {
    public int sumSubarrayMins(int[] arr) {
        final long MOD = 1_000_000_007L;
        long sum = 0;
        for (int i = 0; i < arr.length; i++) {
            int mini = arr[i];
            for (int j = i; j < arr.length; j++) {         // subarray i..j
                mini = Math.min(mini, arr[j]);
                sum = (sum + mini) % MOD;
            }
        }
        return (int) sum;
    }
}
