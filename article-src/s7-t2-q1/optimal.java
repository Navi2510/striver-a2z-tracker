import java.util.*;

class Solution {
    private void solve(int n, StringBuilder cur, List<String> ans) {
        if (cur.length() == n) { ans.add(cur.toString()); return; }   // base case: string poori → save
        cur.append('0');   // Step 1: 0 hamesha lag sakta
        solve(n, cur, ans);   // aage banao
        cur.deleteCharAt(cur.length() - 1);   // undo
        if (cur.length() == 0 || cur.charAt(cur.length() - 1) == '0') {   // Step 2: 1 sirf shuru me ya 0 ke baad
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
