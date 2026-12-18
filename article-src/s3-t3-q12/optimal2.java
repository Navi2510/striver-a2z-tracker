class Solution {
    public int maxProduct(int[] nums) {
        int maxEnd = nums[0], minEnd = nums[0], ans = nums[0];
        for (int i = 1; i < nums.length; i++) {
            int x = nums[i];
            if (x < 0) {                                  // a negative swaps big and small
                int t = maxEnd; maxEnd = minEnd; minEnd = t;
            }
            maxEnd = Math.max(x, maxEnd * x);             // best product ending here
            minEnd = Math.min(x, minEnd * x);             // worst product ending here
            ans = Math.max(ans, maxEnd);
        }
        return ans;
    }
}
