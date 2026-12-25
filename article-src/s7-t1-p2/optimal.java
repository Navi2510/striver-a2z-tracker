import java.util.*;

class Solution {
    public List<List<Integer>> permute(int[] nums) {
        List<List<Integer>> ans = new ArrayList<>();
        List<Integer> ds = new ArrayList<>();
        boolean[] freq = new boolean[nums.length];   // freq[i] = nums[i] ds me liya hua hai?
        solve(nums, ds, freq, ans);
        return ans;
    }

    private void solve(int[] nums, List<Integer> ds, boolean[] freq, List<List<Integer>> ans) {
        // Step 1: base case → ds me saare n elements aa gaye = ek permutation
        if (ds.size() == nums.length) {
            ans.add(new ArrayList<>(ds));
            return;
        }

        // Step 2: har index try karo jo abhi tak nahi liya
        for (int i = 0; i < nums.length; i++) {
            if (!freq[i]) {
                freq[i] = true;   // mark: liya
                ds.add(nums[i]);
                solve(nums, ds, freq, ans);

                // Step 3: backtrack → hatao aur unmark, taaki agla i try ho sake
                ds.remove(ds.size() - 1);
                freq[i] = false;
            }
        }
    }
}
