import java.util.*;

class Solution {
    private void solve(int i, int target, int[] c, List<Integer> cur, List<List<Integer>> ans) {
        if (target == 0) { ans.add(new ArrayList<>(cur)); return; }   // exact sum reached
        if (i == c.length) return;
        if (c[i] <= target) {                                  // pick c[i] and STAY at i (reuse allowed)
            cur.add(c[i]);
            solve(i, target - c[i], c, cur, ans);
            cur.remove(cur.size() - 1);
        }
        solve(i + 1, target, c, cur, ans);                     // move on to the next candidate
    }
    public List<List<Integer>> combinationSum(int[] candidates, int target) {
        List<List<Integer>> ans = new ArrayList<>();
        solve(0, target, candidates, new ArrayList<>(), ans);
        return ans;
    }
}
