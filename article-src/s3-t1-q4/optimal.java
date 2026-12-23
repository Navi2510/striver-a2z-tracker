class Solution {
    public int removeDuplicates(int[] nums) {
        if (nums.length == 0) return 0;

        int i = 0;   // Step 1: i = unique part ka last index

        for (int j = 1; j < nums.length; j++) {   // Step 2: j se baaki scan
            if (nums[j] != nums[i]) {             // nayi value (2 ≠ 1)
                i++;
                nums[i] = nums[j];   // unique part me add
            }
        }

        return i + 1;   // Step 3: unique count
    }
}
