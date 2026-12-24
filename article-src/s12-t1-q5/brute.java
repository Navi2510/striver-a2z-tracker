import java.util.*;

class Solution {
    public boolean checkValidString(String s) {
        return f(s, 0, 0);
    }

    private boolean f(String s, int i, int open) {
        // Step 1: close zyada ho gaye → galat
        if (open < 0) return false;

        // Step 2: end pe sab band hone chahiye
        if (i == s.length()) return open == 0;

        // Step 3: char ke hisaab se aage
        char c = s.charAt(i);
        if (c == '(') return f(s, i + 1, open + 1);
        if (c == ')') return f(s, i + 1, open - 1);

        // Step 4: '*' → teeno try karo: '(' , ')' , khaali
        return f(s, i + 1, open + 1) || f(s, i + 1, open - 1) || f(s, i + 1, open);
    }
}
