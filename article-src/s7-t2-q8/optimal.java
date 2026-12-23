import java.util.*;

class Solution {
    private void solve(int start, int target, int[] c, List<Integer> cur, List<List<Integer>> ans) {
        if (target == 0) {   // base case: save
            ans.add(new ArrayList<>(cur));
            return;
        }

        for (int i = start; i < c.length; i++) {           // Step 1: agle slot ke liye har value
            if (i > start && c[i] == c[i - 1]) continue;   // same level pe same value → skip (duplicate se bacho)
            if (c[i] > target) break;                      // sorted: baaki aur bade
            cur.add(c[i]);

            solve(i + 1, target - c[i], c, cur, ans);   // Step 2: lo aur aage (ek baar use)
            cur.remove(cur.size() - 1);                 // undo
        }
    }

    public List<List<Integer>> combinationSum2(int[] candidates, int target) {
        Arrays.sort(candidates);   // pehle sort
        List<List<Integer>> ans = new ArrayList<>();
        solve(0, target, candidates, new ArrayList<>(), ans);
        return ans;
    }
}
