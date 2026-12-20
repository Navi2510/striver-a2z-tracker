import java.util.*;

class Solution {
    private void solve(int i, int sum, int[] arr, List<Integer> ans) {
        if (i == arr.length) { ans.add(sum); return; }         // one subset finished: record its sum
        solve(i + 1, sum + arr[i], arr, ans);                  // pick arr[i]
        solve(i + 1, sum, arr, ans);                           // not pick arr[i]
    }
    public List<Integer> subsetSums(int[] arr) {
        List<Integer> ans = new ArrayList<>();
        solve(0, 0, arr, ans);
        Collections.sort(ans);
        return ans;
    }
}
