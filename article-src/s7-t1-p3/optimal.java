import java.util.*;

class Solution {
    public List<List<Integer>> permute(int[] nums) {
        List<List<Integer>> ans = new ArrayList<>();
        solve(0, nums, ans);
        return ans;
    }

    private void solve(int ind, int[] nums, List<List<Integer>> ans) {
        // Step 1: base case → har position decide ho gayi, array khud ek permutation hai
        if (ind == nums.length) {
            List<Integer> perm = new ArrayList<>();
            for (int x : nums) perm.add(x);
            ans.add(perm);
            return;
        }

        // Step 2: position ind pe baari-baari har element (ind se aage wala) laao
        for (int i = ind; i < nums.length; i++) {
            swap(nums, ind, i);
            solve(ind + 1, nums, ans);

            // Step 3: backtrack → wapas swap karke array pehle jaisa
            swap(nums, ind, i);
        }
    }

    private void swap(int[] a, int i, int j) {
        int t = a[i];
        a[i] = a[j];
        a[j] = t;
    }
}
