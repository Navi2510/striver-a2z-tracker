import java.util.*;

class Solution {
    private void solve(int open, int close, int n, StringBuilder cur, List<String> ans) {
        if (cur.length() == 2 * n) {   // base case: 2n length → save
            ans.add(cur.toString());
            return;
        }

        if (open < n) {   // Step 1: "(" bacha hai → lagao
            cur.append('(');
            solve(open + 1, close, n, cur, ans);
            cur.deleteCharAt(cur.length() - 1);
        }

        if (close < open) {   // Step 2: ")" sirf jab koi "(" khula ho
            cur.append(')');
            solve(open, close + 1, n, cur, ans);
            cur.deleteCharAt(cur.length() - 1);
        }
    }

    public List<String> generateParenthesis(int n) {
        List<String> ans = new ArrayList<>();
        solve(0, 0, n, new StringBuilder(), ans);   // open 0, close 0 se shuru
        return ans;
    }
}
