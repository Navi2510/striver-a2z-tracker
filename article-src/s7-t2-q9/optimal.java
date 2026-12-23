import java.util.*;

class Solution {
    private void solve(int i, int sum, int[] arr, List<Integer> ans) {
        if (i == arr.length) {   // base case: subset poora → sum save
            ans.add(sum);
            return;
        }

        solve(i + 1, sum + arr[i], arr, ans);   // Step 1: pick → sum me jodo

        solve(i + 1, sum, arr, ans);   // Step 2: not pick
    }

    public List<Integer> subsetSums(int[] arr) {
        List<Integer> ans = new ArrayList<>();
        solve(0, 0, arr, ans);

        Collections.sort(ans);   // Step 3: sort
        return ans;
    }
}
