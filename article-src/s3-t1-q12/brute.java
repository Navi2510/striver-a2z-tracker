class Solution {
    public int singleNumber(int[] nums) {
        for (int i = 0; i < nums.length; i++) {   // Step 1: har value
            int cnt = 0;
            for (int j = 0; j < nums.length; j++) {
                if (nums[j] == nums[i]) cnt++;   // Step 2: poore array me gino
            }

            if (cnt == 1) return nums[i];   // ek hi baar → answer
        }

        return -1;
    }
}
