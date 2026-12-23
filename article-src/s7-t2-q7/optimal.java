import java.util.*;

class Solution {
    private void solve(int i, int target, int[] c, List<Integer> cur, List<List<Integer>> ans) {
        if (target == 0) {   // base case: exact sum → save
            ans.add(new ArrayList<>(cur));
            return;
        }

        if (i == c.length) return;   // candidates khatam

        if (c[i] <= target) {   // Step 1: fit hota → pick aur i pe hi ruko (reuse)
            cur.add(c[i]);
            solve(i, target - c[i], c, cur, ans);   // same i, target kam
            cur.remove(cur.size() - 1);             // undo
        }

        solve(i + 1, target, c, cur, ans);   // Step 2: agle candidate pe jao
    }

    public List<List<Integer>> combinationSum(int[] candidates, int target) {
        List<List<Integer>> ans = new ArrayList<>();
        solve(0, target, candidates, new ArrayList<>(), ans);
        return ans;
    }
}
