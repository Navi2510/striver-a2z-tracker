import java.util.*;

class Solution {
    private boolean isPal(String s, int l, int r) {
        while (l < r) if (s.charAt(l++) != s.charAt(r--)) return false;
        return true;
    }
    private void solve(int start, String s, List<String> cur, List<List<String>> ans) {
        if (start == s.length()) { ans.add(new ArrayList<>(cur)); return; }   // whole string cut
        for (int end = start; end < s.length(); end++) {       // next piece = s[start..end]
            if (isPal(s, start, end)) {                        // cut only if the piece is a palindrome
                cur.add(s.substring(start, end + 1));
                solve(end + 1, s, cur, ans);
                cur.remove(cur.size() - 1);
            }
        }
    }
    public List<List<String>> partition(String s) {
        List<List<String>> ans = new ArrayList<>();
        solve(0, s, new ArrayList<>(), ans);
        return ans;
    }
}
