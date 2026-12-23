class Solution {
    public int[] twoSum(int[] nums, int target) {
        int n = nums.length;

        for (int i = 0; i < n; i++) {   // Step 1: har i

            for (int j = i + 1; j < n; j++) {   // Step 2: uske baad wala har j (har pair ek baar)
                // sum mila → indices return
                if (nums[i] + nums[j] == target) return new int[] {i, j};
            }
        }

        return new int[] {-1, -1};
    }
}
