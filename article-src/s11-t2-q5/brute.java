import java.util.*;

class Solution {
    public int[] replaceWithRank(int[] arr) {
        int n = arr.length;
        int[] ans = new int[n];
        for (int i = 0; i < n; i++) {
            Set<Integer> smaller = new HashSet<>();   // Step 1: arr[i] se chhoti distinct values
            for (int x : arr)
                if (x < arr[i]) smaller.add(x);

            ans[i] = smaller.size() + 1;   // Step 2: rank = distinct chhote + 1
        }
        return ans;
    }
}
