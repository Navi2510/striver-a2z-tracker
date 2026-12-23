class Solution {
    public int[] searchRange(int[] nums, int target) {
        int first = -1, last = -1;

        for (int i = 0; i < nums.length; i++) {   // Step 1: scan
            if (nums[i] == target) {
                if (first == -1) first = i;   // pehli baar mila
                last = i;                     // har baar latest index
            }
        }

        return new int[] {first, last};
    }
}
