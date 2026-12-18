class Solution {
    public void moveZeroes(int[] nums) {
        int n = nums.length;
        int j = -1;
        for (int i = 0; i < n; i++) {     // find the first zero
            if (nums[i] == 0) {
                j = i;
                break;
            }
        }
        if (j == -1) return;              // no zero at all
        for (int i = j + 1; i < n; i++) {
            if (nums[i] != 0) {           // non-zero found after the zero
                int t = nums[i];
                nums[i] = nums[j];
                nums[j] = t;              // swap it into the zero's place
                j++;                      // j moves to the next zero
            }
        }
    }
}
