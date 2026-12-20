import java.util.*;

class Solution {
    private void solve(int i, int[] nums, List<Integer> cur, List<List<Integer>> ans) {
        if (i == nums.length) { ans.add(new ArrayList<>(cur)); return; }   // one subset ready
        cur.add(nums[i]);                                      // pick nums[i]
        solve(i + 1, nums, cur, ans);
        cur.remove(cur.size() - 1);                            // undo the pick
        solve(i + 1, nums, cur, ans);                          // not pick nums[i]
    }
    public List<List<Integer>> subsets(int[] nums) {
        List<List<Integer>> ans = new ArrayList<>();
        solve(0, nums, new ArrayList<>(), ans);
        return ans;
    }
}
