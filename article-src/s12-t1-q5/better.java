import java.util.*;

class Solution {
    public boolean checkValidString(String s) {
        int n = s.length();
        Boolean[][] dp = new Boolean[n + 1][n + 2];   // (i, open) ka answer yaad
        return f(s, 0, 0, dp);
    }

    private boolean f(String s, int i, int open, Boolean[][] dp) {
        // Step 1: base cases same
        if (open < 0) return false;
        if (i == s.length()) return open == 0;
        if (open > s.length()) return false;

        // Step 2: pehle solve hua to wahi do
        if (dp[i][open] != null) return dp[i][open];

        // Step 3: same choices, answer save
        char c = s.charAt(i);
        boolean res;
        if (c == '(') res = f(s, i + 1, open + 1, dp);
        else if (c == ')') res = f(s, i + 1, open - 1, dp);
        else res = f(s, i + 1, open + 1, dp) || f(s, i + 1, open - 1, dp) || f(s, i + 1, open, dp);
        return dp[i][open] = res;
    }
}
