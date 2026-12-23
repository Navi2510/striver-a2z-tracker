import java.util.*;

class Solution {
    private boolean isPal(String s, int l, int r) {
        // palindrome check: dono ends andar
        while (l < r)
            if (s.charAt(l++) != s.charAt(r--)) return false;
        return true;
    }

    private void solve(int start, String s, List<String> cur, List<List<String>> ans) {
        if (start == s.length()) {   // base case: poori string kat gayi → save
            ans.add(new ArrayList<>(cur));
            return;
        }

        for (int end = start; end < s.length(); end++) {   // Step 1: agla piece s[start..end]

            if (isPal(s, start, end)) {   // Step 2: palindrome ho tabhi kaato
                cur.add(s.substring(start, end + 1));

                solve(end + 1, s, cur, ans);   // Step 3: baaki string
                cur.remove(cur.size() - 1);    // undo
            }
        }
    }

    public List<List<String>> partition(String s) {
        List<List<String>> ans = new ArrayList<>();
        solve(0, s, new ArrayList<>(), ans);
        return ans;
    }
}
