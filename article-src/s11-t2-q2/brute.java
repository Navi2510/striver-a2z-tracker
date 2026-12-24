import java.util.*;

class Solution {
    public int kthSmallest(int[] arr, int k) {
        int[] a = arr.clone();

        Arrays.sort(a);   // Step 1: sort

        return a[k - 1];   // Step 2: index k-1
    }
}
