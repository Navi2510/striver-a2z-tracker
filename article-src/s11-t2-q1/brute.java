import java.util.*;

class Solution {
    public int findKthLargest(int[] nums, int k) {
        int[] a = nums.clone();

        Arrays.sort(a);   // Step 1: sort

        return a[a.length - k];   // Step 2: end se k-th
    }
}
