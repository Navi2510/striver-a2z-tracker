import java.util.HashMap;

class Solution {
    public int[] twoSum(int[] nums, int target) {
        HashMap<Integer, Integer> seen = new HashMap<>();   // value → index
        for (int i = 0; i < nums.length; i++) {
            int need = target - nums[i];   // Step 1: partner chahiye: 9 - 7 = 2

            if (seen.containsKey(need)) {   // Step 2: partner pehle dekha → answer
                return new int[] {seen.get(need), i};
            }

            seen.put(nums[i], i);   // Step 3: apni value save karo
        }

        return new int[] {-1, -1};
    }
}
