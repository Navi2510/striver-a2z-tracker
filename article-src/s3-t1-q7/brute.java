import java.util.ArrayList;

class Solution {
    public void moveZeroes(int[] nums) {
        int n = nums.length;
        ArrayList<Integer> temp = new ArrayList<>();
        for (int x : nums) {
            if (x != 0) temp.add(x);      // 1. collect non-zeros in order
        }
        for (int i = 0; i < temp.size(); i++) {
            nums[i] = temp.get(i);        // 2. write them at the front
        }
        for (int i = temp.size(); i < n; i++) {
            nums[i] = 0;                  // 3. fill the rest with zeros
        }
    }
}
