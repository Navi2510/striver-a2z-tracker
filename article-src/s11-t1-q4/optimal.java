import java.util.*;

class Solution {
    // i ko neeche utaaro jab tak bada child usse bada hai
    private void heapify(int[] a, int n, int i) {
        while (true) {
            int l = 2 * i + 1, r = 2 * i + 2, big = i;
            if (l < n && a[l] > a[big]) big = l;   // bada child
            if (r < n && a[r] > a[big]) big = r;
            if (big == i) return;   // sahi jagah
            int t = a[i];
            a[i] = a[big];
            a[big] = t;
            i = big;
        }
    }

    public int[] convertMinToMaxHeap(int[] arr) {
        int[] a = arr.clone();
        int n = a.length;

        for (int i = (n - 2) / 2; i >= 0; i--) heapify(a, n, i);   // Step 1: last parent se root tak heapify
        return a;
    }
}
