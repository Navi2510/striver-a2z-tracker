import java.util.TreeSet;

class Solution {
    public int removeDuplicates(int[] nums) {
        TreeSet<Integer> set = new TreeSet<>();   // Step 1: set me daalo → unique + sorted
        for (int x : nums) {
            set.add(x);
        }

        int k = 0;   // Step 2: set ki values wapas front me
        for (int x : set) {
            nums[k++] = x;
        }

        return k;   // unique count
    }
}
