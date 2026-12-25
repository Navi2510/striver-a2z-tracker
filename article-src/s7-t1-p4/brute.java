import java.util.*;

class Solution {
    public String getPermutation(int n, int k) {
        // Step 1: "123..n" ke saare permutations recursion (swap) se banao
        char[] s = new char[n];
        for (int i = 0; i < n; i++) s[i] = (char) ('1' + i);
        List<String> all = new ArrayList<>();
        solve(0, s, all);

        // Step 2: sort → k-th permutation index k - 1 pe
        Collections.sort(all);
        return all.get(k - 1);
    }

    private void solve(int ind, char[] s, List<String> all) {
        if (ind == s.length) {
            all.add(new String(s));
            return;
        }
        for (int i = ind; i < s.length; i++) {
            char t = s[ind];
            s[ind] = s[i];
            s[i] = t;
            solve(ind + 1, s, all);
            t = s[ind];
            s[ind] = s[i];
            s[i] = t;
        }
    }
}
