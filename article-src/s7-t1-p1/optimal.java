import java.util.*;

class Solution {
    public List<List<Integer>> subsequences(int[] arr) {
        List<List<Integer>> ans = new ArrayList<>();
        List<Integer> ds = new ArrayList<>();
        solve(0, arr, ds, ans);
        return ans;
    }

    private void solve(int ind, int[] arr, List<Integer> ds, List<List<Integer>> ans) {
        // Step 1: base case → saare index decide ho gaye, ds ek subsequence hai
        if (ind == arr.length) {
            ans.add(new ArrayList<>(ds));   // copy save (ds aage badlega)
            return;
        }

        // Step 2: PICK → arr[ind] ko ds me daalo, agle index pe jao
        ds.add(arr[ind]);
        solve(ind + 1, arr, ds, ans);

        // Step 3: wapas aake hatao (trial room: kapda utaaro), phir NOT PICK
        ds.remove(ds.size() - 1);
        solve(ind + 1, arr, ds, ans);
    }
}
