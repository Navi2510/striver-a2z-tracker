class Solution {
    public int findMin(int[] nums) {
        int mini = Integer.MAX_VALUE;   // Step 1: har value se min
        for (int v : nums) mini = Math.min(mini, v);
        return mini;
    }
}
