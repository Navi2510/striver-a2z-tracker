import java.util.*;

class Solution {
    private void solve(int n, StringBuilder cur, List<String> ans) {
        if (cur.length() == n) { ans.add(cur.toString()); return; }   // string complete
        cur.append('0');                                       // 0 can always be placed
        solve(n, cur, ans);
        cur.deleteCharAt(cur.length() - 1);                    // undo
        if (cur.length() == 0 || cur.charAt(cur.length() - 1) == '0') {   // 1 only after a 0 (or at start)
            cur.append('1');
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
