import java.util.HashMap;

class Solution {
    public int subarraySum(int[] nums, int k) {
        HashMap<Integer, Integer> freq = new HashMap<>();      // prefix sum -> how many times seen
        freq.put(0, 1);                                        // empty prefix
        int preSum = 0, cnt = 0;
        for (int x : nums) {
            preSum += x;
            cnt += freq.getOrDefault(preSum - k, 0);           // every earlier prefix = preSum - k
            freq.put(preSum, freq.getOrDefault(preSum, 0) + 1);
        }
        return cnt;
    }
}
