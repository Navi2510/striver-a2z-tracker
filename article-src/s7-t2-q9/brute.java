import java.util.*;

class Solution {
    public List<Integer> subsetSums(int[] arr) {
        int n = arr.length;
        List<Integer> ans = new ArrayList<>();

        for (int mask = 0; mask < (1 << n); mask++) {   // Step 1: har mask = ek subset
            int sum = 0;
            for (int i = 0; i < n; i++)
                if ((mask >> i & 1) == 1) sum += arr[i];
            ans.add(sum);   // uska sum
        }

        Collections.sort(ans);   // Step 2: sort
        return ans;
    }
}
