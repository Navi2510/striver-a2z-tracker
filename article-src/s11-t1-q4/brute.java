import java.util.*;

class Solution {
    public int[] convertMinToMaxHeap(int[] arr) {
        int[] a = arr.clone();

        Arrays.sort(a);   // Step 1: sort ascending

        for (int i = 0, j = a.length - 1; i < j; i++, j--) {   // Step 2: ulta → descending
            int t = a[i];
            a[i] = a[j];
            a[j] = t;
        }
        return a;   // descending array hamesha max heap hota
    }
}
