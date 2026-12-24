import java.util.*;

class Solution {
    public boolean isMinHeap(int[] arr) {
        int n = arr.length;

        for (int i = 0; i <= (n - 2) / 2; i++) {   // Step 1: sirf parents (last parent = (n-2)/2)
            int l = 2 * i + 1, r = 2 * i + 2;

            if (l < n && arr[i] > arr[l]) return false;   // Step 2: left child chhota → heap nahi
            if (r < n && arr[i] > arr[r]) return false;   // right child chhota → heap nahi
        }

        return true;   // Step 3: har parent ≤ children
    }
}
