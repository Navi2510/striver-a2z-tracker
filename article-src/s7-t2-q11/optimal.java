import java.util.*;

class Solution {
    private void solve(int num, int k, int n, List<Integer> cur, List<List<Integer>> ans) {
        if (cur.size() == k) {                                 // picked k numbers
            if (n == 0) ans.add(new ArrayList<>(cur));         // and they add up exactly
            return;
        }
        for (int d = num; d <= 9 && d <= n; d++) {             // next number is bigger than the last
            cur.add(d);
            solve(d + 1, k, n - d, cur, ans);
            cur.remove(cur.size() - 1);
        }
    }
    public List<List<Integer>> combinationSum3(int k, int n) {
        List<List<Integer>> ans = new ArrayList<>();
        solve(1, k, n, new ArrayList<>(), ans);
        return ans;
    }
}
