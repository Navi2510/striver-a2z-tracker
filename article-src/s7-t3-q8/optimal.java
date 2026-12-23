import java.util.*;

class Solution {
    private void solve(int i, String num, int target, String expr, long value, long last, List<String> ans) {
        if (i == num.length()) {   // base case: saare digits use → value target? save
            if (value == target) ans.add(expr);
            return;
        }

        for (int j = i; j < num.length(); j++) {        // Step 1: agla number num[i..j]
            if (j > i && num.charAt(i) == '0') break;   // leading zero wala number nahi
            String part = num.substring(i, j + 1);
            long cur = Long.parseLong(part);
            if (i == 0) {   // pehla number: operator nahi
                solve(j + 1, num, target, part, cur, cur, ans);
            } else {
                // Step 2: + → value + cur, last = cur
                solve(j + 1, num, target, expr + "+" + part, value + cur, cur, ans);
                // - → last = -cur
                solve(j + 1, num, target, expr + "-" + part, value - cur, -cur, ans);
                // * → pichhla term hatao, last*cur jodo (precedence)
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
