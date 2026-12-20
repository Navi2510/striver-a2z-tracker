import java.util.*;

class Solution {
    private static final String[] MAP = {"", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"};
    private void solve(int i, String digits, StringBuilder cur, List<String> ans) {
        if (i == digits.length()) { ans.add(cur.toString()); return; }   // one letter per digit chosen
        for (char ch : MAP[digits.charAt(i) - '0'].toCharArray()) {      // try every letter of this key
            cur.append(ch);
            solve(i + 1, digits, cur, ans);
            cur.deleteCharAt(cur.length() - 1);
        }
    }
    public List<String> letterCombinations(String digits) {
        List<String> ans = new ArrayList<>();
        if (digits.isEmpty()) return ans;                      // no digits -> no combinations
        solve(0, digits, new StringBuilder(), ans);
        return ans;
    }
}
