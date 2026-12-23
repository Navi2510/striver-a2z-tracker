import java.util.*;

class Solution {
    public int[] countNGEs(int[] arr, int[] indices) {
        int[] ans = new int[indices.length];

        for (int q = 0; q < indices.length; q++) {   // Step 1: har query
            int idx = indices[q], cnt = 0;

            for (int j = idx + 1; j < arr.length; j++)   // Step 2: right me sab
                if (arr[j] > arr[idx]) cnt++;            // bada → count
            ans[q] = cnt;
        }

        return ans;
    }
}
