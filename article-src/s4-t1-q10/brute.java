class Solution {
    public int findMin(int[] nums) {
        int mini = Integer.MAX_VALUE;
        for (int v : nums) mini = Math.min(mini, v);
        return mini;
    }
}
