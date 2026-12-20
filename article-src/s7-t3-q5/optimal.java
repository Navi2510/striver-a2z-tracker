import java.util.*;

class Solution {
    private boolean canBreak(int start, String s, Set<String> dict, Boolean[] memo) {
        if (start == s.length()) return true;
        if (memo[start] != null) return memo[start];           // already solved this suffix
        for (int end = start + 1; end <= s.length(); end++) {
            if (dict.contains(s.substring(start, end)) && canBreak(end, s, dict, memo)) return memo[start] = true;
        }
        return memo[start] = false;
    }
    public boolean wordBreak(String s, List<String> wordDict) {
        return canBreak(0, s, new HashSet<>(wordDict), new Boolean[s.length()]);
    }
}
