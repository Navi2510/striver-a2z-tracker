import java.util.*;

class Solution {
    private void solve(int i, int target, int[] c, List<Integer> cur, Set<List<Integer>> seen) {
        if (target == 0) {   // base case: set me save (duplicates hat jaate)
            seen.add(new ArrayList<>(cur));
            return;
        }

        if (i == c.length || c[i] > target) return;   // sorted: aage kuch fit nahi
        cur.add(c[i]);

        solve(i + 1, target - c[i], c, cur, seen);   // Step 1: pick (ek hi baar)
        cur.remove(cur.size() - 1);

        solve(i + 1, target, c, cur, seen);   // Step 2: not pick
    }

    public List<List<Integer>> combinationSum2(int[] candidates, int target) {
        Arrays.sort(candidates);   // sort → same combos same list ban jaate
        Set<List<Integer>> seen = new HashSet<>();
        solve(0, target, candidates, new ArrayList<>(), seen);
        return new ArrayList<>(seen);
    }
}
