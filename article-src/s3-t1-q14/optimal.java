import java.util.HashMap;

class Solution {
    public int longestSubarray(int[] a, long k) {
        HashMap<Long, Integer> preSumMap = new HashMap<>();   // prefix sum → pehla index jahan mila
        long sum = 0;
        int maxLen = 0;
        for (int i = 0; i < a.length; i++) {
            sum += a[i];                                      // Step 1: i tak prefix sum
            if (sum == k) maxLen = Math.max(maxLen, i + 1);   // shuru se i tak hi k

            long rem = sum - k;   // Step 2: pehle (sum - k) mila tha to beech ka part = k
            if (preSumMap.containsKey(rem)) {
                maxLen = Math.max(maxLen, i - preSumMap.get(rem));   // length = i - us index
            }

            if (!preSumMap.containsKey(sum)) {   // Step 3: sirf pehli baar save (sabse left = sabse lamba)
                preSumMap.put(sum, i);
            }
        }

        return maxLen;
    }
}
