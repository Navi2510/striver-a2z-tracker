import java.util.*;

class Solution {
    public int[] sortKSorted(int[] arr, int k) {
        int[] a = arr.clone();
        Arrays.sort(a);   // k ka fayda nahi uthaya, seedha sort
        return a;
    }
}
