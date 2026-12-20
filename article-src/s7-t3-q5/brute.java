import java.util.*;

class Solution {
    private boolean canBreak(int start, String s, Set<String> dict) {
        if (start == s.length()) return true;                  // the whole string was split
        for (int end = start + 1; end <= s.length(); end++) {  // try every first word s[start..end)
            if (dict.contains(s.substring(start, end)) && canBreak(end, s, dict)) return true;
        }
        return false;
    }
    public boolean wordBreak(String s, List<String> wordDict) {
        return canBreak(0, s, new HashSet<>(wordDict));
    }
}
