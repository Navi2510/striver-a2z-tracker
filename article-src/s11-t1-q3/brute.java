import java.util.*;

class Solution {
    // har node ke liye: wo apne subtree ke har node se chhota/equal hona chahiye
    private boolean ok(int[] arr, int i, int root) {
        if (i >= arr.length) return true;
        if (arr[i] < arr[root]) return false;   // subtree me root se chhota mila
        return ok(arr, 2 * i + 1, root) && ok(arr, 2 * i + 2, root);
    }

    public boolean isMinHeap(int[] arr) {
        for (int i = 0; i < arr.length; i++) {   // Step 1: har node ko root maan ke

            if (!ok(arr, 2 * i + 1, i) || !ok(arr, 2 * i + 2, i)) return false;   // Step 2: poora subtree check
        }
        return true;
    }
}
