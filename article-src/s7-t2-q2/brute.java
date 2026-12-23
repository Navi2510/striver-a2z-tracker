import java.util.*;

class Solution {
    private boolean valid(String s) {
        int bal = 0;
        for (char c : s.toCharArray()) {
            bal += (c == '(') ? 1 : -1;
            if (bal < 0) return false;   // )" bina "(" ke → invalid
        }

        return bal == 0;
    }

    private void all(int len, StringBuilder cur, List<String> ans) {
        if (cur.length() == len) {
            if (valid(cur.toString())) ans.add(cur.toString());   // Step 2: end me check
            return;
        }

        cur.append('(');   // Step 1: har position pe "(" aur ")" dono try
        all(len, cur, ans);
        cur.deleteCharAt(cur.length() - 1);
        cur.append(')');
        all(len, cur, ans);
        cur.deleteCharAt(cur.length() - 1);
    }

    public List<String> generateParenthesis(int n) {
        List<String> ans = new ArrayList<>();
        all(2 * n, new StringBuilder(), ans);
        return ans;
    }
}
