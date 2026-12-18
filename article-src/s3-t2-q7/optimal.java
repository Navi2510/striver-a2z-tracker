class Solution {
    public int[] rearrangeArray(int[] nums) {
        int n = nums.length;
        int[] ans = new int[n];
        int posIndex = 0, negIndex = 1;                     // next free even / odd slot
        for (int x : nums) {
            if (x > 0) {
                ans[posIndex] = x;
                posIndex += 2;
            } else {
                ans[negIndex] = x;
                negIndex += 2;
            }
        }
        return ans;
    }
}
