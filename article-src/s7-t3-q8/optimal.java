import java.util.*;

class Solution {
    // value = result so far, last = the last term (needed to undo it for '*')
    private void solve(int i, String num, int target, String expr, long value, long last, List<String> ans) {
        if (i == num.length()) {
            if (value == target) ans.add(expr);
            return;
        }
        for (int j = i; j < num.length(); j++) {
            if (j > i && num.charAt(i) == '0') break;          // no numbers with a leading zero
            String part = num.substring(i, j + 1);
            long cur = Long.parseLong(part);
            if (i == 0) {
                solve(j + 1, num, target, part, cur, cur, ans);   // first number: no operator before it
            } else {
                solve(j + 1, num, target, expr + "+" + part, value + cur, cur, ans);
                solve(j + 1, num, target, expr + "-" + part, value - cur, -cur, ans);
                solve(j + 1, num, target, expr + "*" + part, value - last + last * cur, last * cur, ans);
            }
        }
    }
    public List<String> addOperators(String num, int target) {
        List<String> ans = new ArrayList<>();
        solve(0, num, target, "", 0, 0, ans);
        return ans;
    }
}
