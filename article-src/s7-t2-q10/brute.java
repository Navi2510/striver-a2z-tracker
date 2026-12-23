import java.util.*;

class Solution {
    private void solve(int i, int[] nums, List<Integer> cur, Set<List<Integer>> seen) {
        if (i == nums.length) {   // base case: set me (repeats hat jaate)
            seen.add(new ArrayList<>(cur));
            return;
        }

        cur.add(nums[i]);   // Step 1: pick
        solve(i + 1, nums, cur, seen);
        cur.remove(cur.size() - 1);   // undo, phir not pick
        solve(i + 1, nums, cur, seen);
    }

    public List<List<Integer>> subsetsWithDup(int[] nums) {
        Arrays.sort(nums);   // sort → same subset same list
        Set<List<Integer>> seen = new HashSet<>();
        solve(0, nums, new ArrayList<>(), seen);
        return new ArrayList<>(seen);
    }
}
