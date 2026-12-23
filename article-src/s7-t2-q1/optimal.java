import java.util.*;

class Solution {
    private void solve(int n, StringBuilder cur, List<String> ans) {
        if (cur.length() == n) {   // base case: string poori → save
            ans.add(cur.toString());
            return;
        }

        cur.append('0');                      // Step 1: 0 hamesha lag sakta
        solve(n, cur, ans);                   // aage banao
        cur.deleteCharAt(cur.length() - 1);   // undo

        // Step 2: 1 sirf shuru me ya 0 ke baad
        if (cur.length() == 0 || cur.charAt(cur.length() - 1) == '0') {
            cur.append('1');   // 1 lagao, recurse, undo
            solve(n, cur, ans);
            cur.deleteCharAt(cur.length() - 1);
        }
    }

    public List<String> generateBinaryStrings(int n) {
        List<String> ans = new ArrayList<>();
        solve(n, new StringBuilder(), ans);
        return ans;
    }
}
