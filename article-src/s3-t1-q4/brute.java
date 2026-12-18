import java.util.TreeSet;

class Solution {
    public int removeDuplicates(int[] nums) {
        TreeSet<Integer> set = new TreeSet<>();   // unique + sorted
        for (int x : nums) {
            set.add(x);
        }
        int k = 0;
        for (int x : set) {               // write uniques back to the front
            nums[k++] = x;
        }
        return k;
    }
}
