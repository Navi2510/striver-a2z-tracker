import java.util.HashMap;

class Solution {
    public int majorityElement(int[] nums) {
        HashMap<Integer, Integer> freq = new HashMap<>();
        for (int x : nums) {
            freq.put(x, freq.getOrDefault(x, 0) + 1);   // Step 1: count badhao

            if (freq.get(x) > nums.length / 2) return x;   // Step 2: n/2 cross → answer
        }

        return -1;
    }
}
