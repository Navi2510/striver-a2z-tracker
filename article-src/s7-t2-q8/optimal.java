import java.util.*;

class Solution {
    private void solve(int start, int target, int[] c, List<Integer> cur, List<List<Integer>> ans) {
        if (target == 0) { ans.add(new ArrayList<>(cur)); return; }
        for (int i = start; i < c.length; i++) {               // choose the NEXT element of the combo
            if (i > start && c[i] == c[i - 1]) continue;       // same value at the same position -> skip
            if (c[i] > target) break;                          // sorted: the rest are bigger
            cur.add(c[i]);
            solve(i + 1, target - c[i], c, cur, ans);          // each element used once
            cur.remove(cur.size() - 1);
        }
    }
    public List<List<Integer>> combinationSum2(int[] candidates, int target) {
        Arrays.sort(candidates);
        List<List<Integer>> ans = new ArrayList<>();
        solve(0, target, candidates, new ArrayList<>(), ans);
        return ans;
    }
}
