import java.util.*;

class Solution {
    private void solve(int i, int target, int[] c, List<Integer> cur, Set<List<Integer>> seen) {
        if (target == 0) { seen.add(new ArrayList<>(cur)); return; }   // set removes duplicates
        if (i == c.length || c[i] > target) return;            // sorted: nothing further fits
        cur.add(c[i]);
        solve(i + 1, target - c[i], c, cur, seen);             // pick (each element once)
        cur.remove(cur.size() - 1);
        solve(i + 1, target, c, cur, seen);                    // not pick
    }
    public List<List<Integer>> combinationSum2(int[] candidates, int target) {
        Arrays.sort(candidates);                               // equal combos become identical lists
        Set<List<Integer>> seen = new HashSet<>();
        solve(0, target, candidates, new ArrayList<>(), seen);
        return new ArrayList<>(seen);
    }
}
