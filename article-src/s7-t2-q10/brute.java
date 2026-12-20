import java.util.*;

class Solution {
    private void solve(int i, int[] nums, List<Integer> cur, Set<List<Integer>> seen) {
        if (i == nums.length) { seen.add(new ArrayList<>(cur)); return; }   // set drops repeats
        cur.add(nums[i]);
        solve(i + 1, nums, cur, seen);
        cur.remove(cur.size() - 1);
        solve(i + 1, nums, cur, seen);
    }
    public List<List<Integer>> subsetsWithDup(int[] nums) {
        Arrays.sort(nums);                                     // same subset -> same list
        Set<List<Integer>> seen = new HashSet<>();
        solve(0, nums, new ArrayList<>(), seen);
        return new ArrayList<>(seen);
    }
}
