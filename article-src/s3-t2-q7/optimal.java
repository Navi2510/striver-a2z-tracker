class Solution {
    public int[] rearrangeArray(int[] nums) {
        int n = nums.length;
        int[] ans = new int[n];

        int posIndex = 0, negIndex = 1;   // Step 1: agla khaali even / odd slot
        for (int x : nums) {
            if (x > 0) {   // Step 2: positive → even slot
                ans[posIndex] = x;
                posIndex += 2;   // agla even
            } else {
                ans[negIndex] = x;
                negIndex += 2;   // negative → odd slot, agla odd
            }
        }

        return ans;
    }
}
