import java.util.*;

class Solution {
    public int[] countNGEs(int[] arr, int[] indices) {
        int[] ans = new int[indices.length];
        for (int q = 0; q < indices.length; q++) {
            int idx = indices[q], cnt = 0;
            for (int j = idx + 1; j < arr.length; j++)
                if (arr[j] > arr[idx]) cnt++;              // every greater element to the right
            ans[q] = cnt;
        }
        return ans;
    }
}
