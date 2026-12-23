import java.util.*;

class Solution {
    private boolean canBreak(int start, String s, Set<String> dict, Boolean[] memo) {
        if (start == s.length()) return true;   // base case

        if (memo[start] != null) return memo[start];   // Step 1: ye suffix pehle solve → wahi answer

        for (int end = start + 1; end <= s.length(); end++) {   // Step 2: har pehla word
            if (dict.contains(s.substring(start, end)) && canBreak(end, s, dict, memo)) return memo[start] = true;
        }

        return memo[start] = false;   // Step 3: koi tareeka nahi → false yaad rakho
    }

    public boolean wordBreak(String s, List<String> wordDict) {
        return canBreak(0, s, new HashSet<>(wordDict), new Boolean[s.length()]);
    }
}
