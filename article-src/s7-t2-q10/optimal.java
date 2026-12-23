import java.util.*;

class Solution {
    private void solve(int start, int[] nums, List<Integer> cur, List<List<Integer>> ans) {
        ans.add(new ArrayList<>(cur));   // Step 1: har node ek subset → save

        for (int i = start; i < nums.length; i++) {              // Step 2: agla element chuno
            if (i > start && nums[i] == nums[i - 1]) continue;   // same level pe same value → skip
            cur.add(nums[i]);
            solve(i + 1, nums, cur, ans);   // lo aur aage
            cur.remove(cur.size() - 1);     // undo
        }
    }

    public List<List<Integer>> subsetsWithDup(int[] nums) {
        Arrays.sort(nums);   // pehle sort
        List<List<Integer>> ans = new ArrayList<>();
        solve(0, nums, new ArrayList<>(), ans);
        return ans;
    }
}
