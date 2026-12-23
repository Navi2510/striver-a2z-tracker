import java.util.*;

class Solution {
    // digit → letters
    private static final String[] MAP = {"", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"};
    private void solve(int i, String digits, StringBuilder cur, List<String> ans) {
        if (i == digits.length()) {   // base case: har digit ka letter chuna → save
            ans.add(cur.toString());
            return;
        }

        for (char ch : MAP[digits.charAt(i) - '0'].toCharArray()) {   // Step 1: is digit ka har letter
            cur.append(ch);

            solve(i + 1, digits, cur, ans);       // Step 2: agla digit
            cur.deleteCharAt(cur.length() - 1);   // undo
        }
    }

    public List<String> letterCombinations(String digits) {
        List<String> ans = new ArrayList<>();
        if (digits.isEmpty()) return ans;   // khaali input → khaali list
        solve(0, digits, new StringBuilder(), ans);
        return ans;
    }
}
