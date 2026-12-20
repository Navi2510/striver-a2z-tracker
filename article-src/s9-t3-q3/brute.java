import java.util.*;

class Solution {
    public int[] nextSmallerElement(int[] arr) {
        int n = arr.length;
        int[] ans = new int[n];
        for (int i = 0; i < n; i++) {
            ans[i] = -1;
            for (int j = i + 1; j < n; j++)
                if (arr[j] < arr[i]) { ans[i] = arr[j]; break; }
        }
        return ans;
    }
}
