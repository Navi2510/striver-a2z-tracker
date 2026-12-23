import java.util.ArrayList;

class Solution {
    public void moveZeroes(int[] nums) {
        int n = nums.length;
        ArrayList<Integer> temp = new ArrayList<>();
        for (int x : nums) {
            if (x != 0) temp.add(x);   // Step 1: non-zeros order me collect
        }

        for (int i = 0; i < temp.size(); i++) {
            nums[i] = temp.get(i);   // Step 2: front me likho
        }

        for (int i = temp.size(); i < n; i++) {
            nums[i] = 0;   // Step 3: baaki zero
        }
    }
}
