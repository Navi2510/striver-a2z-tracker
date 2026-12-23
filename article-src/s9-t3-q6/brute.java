import java.util.*;

class Solution {
    public int sumSubarrayMins(int[] arr) {
        final long MOD = 1_000_000_007L;
        long sum = 0;

        for (int i = 0; i < arr.length; i++) {   // Step 1: har start

            int mini = arr[i];   // Step 2: subarray i..j ka running min
            for (int j = i; j < arr.length; j++) {
                mini = Math.min(mini, arr[j]);
                sum = (sum + mini) % MOD;   // min jodo
            }
        }

        return (int) sum;
    }
}
