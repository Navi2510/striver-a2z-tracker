import java.util.HashMap;

class Solution {
    public int longestSubarray(int[] a, long k) {
        HashMap<Long, Integer> preSumMap = new HashMap<>();   // prefix sum -> first index
        long sum = 0;
        int maxLen = 0;
        for (int i = 0; i < a.length; i++) {
            sum += a[i];
            if (sum == k) maxLen = Math.max(maxLen, i + 1);   // whole prefix
            long rem = sum - k;
            if (preSumMap.containsKey(rem)) {                 // a[idx+1..i] sums to k
                maxLen = Math.max(maxLen, i - preSumMap.get(rem));
            }
            if (!preSumMap.containsKey(sum)) {                // keep the leftmost index
                preSumMap.put(sum, i);
            }
        }
        return maxLen;
    }
}
