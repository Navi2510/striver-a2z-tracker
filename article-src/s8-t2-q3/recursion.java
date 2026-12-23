import java.util.*;

class Solution {
    private void solve(int i, int[] nums, List<Integer> cur, List<List<Integer>> ans) {
        if (i == nums.length) {   // base case: subset ready
            ans.add(new ArrayList<>(cur));
            return;
        }

        cur.add(nums[i]);   // Step 1: pick
        solve(i + 1, nums, cur, ans);
        cur.remove(cur.size() - 1);   // undo

        solve(i + 1, nums, cur, ans);   // Step 2: not pick
    }

    public List<List<Integer>> subsets(int[] nums) {
        List<List<Integer>> ans = new ArrayList<>();
        solve(0, nums, new ArrayList<>(), ans);
        return ans;
    }
}
