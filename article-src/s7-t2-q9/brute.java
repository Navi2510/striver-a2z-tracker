import java.util.*;

class Solution {
    public List<Integer> subsetSums(int[] arr) {
        int n = arr.length;
        List<Integer> ans = new ArrayList<>();
        for (int mask = 0; mask < (1 << n); mask++) {          // each mask = one subset
            int sum = 0;
            for (int i = 0; i < n; i++) if ((mask >> i & 1) == 1) sum += arr[i];
            ans.add(sum);
        }
        Collections.sort(ans);
        return ans;
    }
}
