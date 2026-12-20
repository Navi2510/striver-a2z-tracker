import java.util.*;

class Solution {
    private void solve(int open, int close, int n, StringBuilder cur, List<String> ans) {
        if (cur.length() == 2 * n) { ans.add(cur.toString()); return; }
        if (open < n) {                                        // still have '(' left to use
            cur.append('(');
            solve(open + 1, close, n, cur, ans);
            cur.deleteCharAt(cur.length() - 1);
        }
        if (close < open) {                                    // a ')' must close an open '('
            cur.append(')');
            solve(open, close + 1, n, cur, ans);
            cur.deleteCharAt(cur.length() - 1);
        }
    }
    public List<String> generateParenthesis(int n) {
        List<String> ans = new ArrayList<>();
        solve(0, 0, n, new StringBuilder(), ans);
        return ans;
    }
}
