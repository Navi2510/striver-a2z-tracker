import java.util.ArrayList;

class Solution {
    public int[] rearrangeArray(int[] nums) {
        ArrayList<Integer> pos = new ArrayList<>(), neg = new ArrayList<>();
        for (int x : nums) {
            if (x > 0) pos.add(x);
            else neg.add(x);
        }
        for (int i = 0; i < nums.length / 2; i++) {
            nums[2 * i] = pos.get(i);                       // even index: positive
            nums[2 * i + 1] = neg.get(i);                   // odd index: negative
        }
        return nums;
    }
}
