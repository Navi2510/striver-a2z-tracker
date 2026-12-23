import java.util.*;

class Solution {
    private boolean canBreak(int start, String s, Set<String> dict) {
        if (start == s.length()) return true;   // base case: poori string tooti

        for (int end = start + 1; end <= s.length(); end++) {   // Step 1: har pehla word s[start..end)

            // Step 2: dict me hai aur baaki bhi tootti → true
            if (dict.contains(s.substring(start, end)) && canBreak(end, s, dict)) return true;
        }

        return false;
    }

    public boolean wordBreak(String s, List<String> wordDict) {
        return canBreak(0, s, new HashSet<>(wordDict));
    }
}
