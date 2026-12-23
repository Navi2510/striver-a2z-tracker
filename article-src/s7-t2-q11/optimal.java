import java.util.*;

class Solution {
    private void solve(int num, int k, int n, List<Integer> cur, List<List<Integer>> ans) {
        if (cur.size() == k) {                           // base case: k numbers chun liye
            if (n == 0) ans.add(new ArrayList<>(cur));   // sum exact → save
            return;
        }

        for (int d = num; d <= 9 && d <= n; d++) {   // Step 1: agla digit pichhle se bada, aur bache sum se zyada nahi
            cur.add(d);

            solve(d + 1, k, n - d, cur, ans);   // Step 2: d lo, aage d+1 se
            cur.remove(cur.size() - 1);         // undo
        }
    }

    public List<List<Integer>> combinationSum3(int k, int n) {
        List<List<Integer>> ans = new ArrayList<>();
        solve(1, k, n, new ArrayList<>(), ans);
        return ans;
    }
}
