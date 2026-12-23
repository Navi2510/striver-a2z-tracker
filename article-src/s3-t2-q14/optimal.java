import java.util.HashMap;

class Solution {
    public int subarraySum(int[] nums, int k) {
        HashMap<Integer, Integer> freq = new HashMap<>();   // prefix sum → kitni baar aaya

        freq.put(0, 1);   // Step 1: empty prefix (shuru se hi k wale piece ke liye)
        int preSum = 0, cnt = 0;
        for (int x : nums) {
            preSum += x;                               // Step 2: prefix sum
            cnt += freq.getOrDefault(preSum - k, 0);   // pehle ke jitne prefix = preSum - k, utne pieces

            freq.put(preSum, freq.getOrDefault(preSum, 0) + 1);   // Step 3: apna prefix count karo
        }

        return cnt;
    }
}
