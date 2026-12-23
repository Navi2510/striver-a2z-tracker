import java.util.*;

class Solution {
    public int lengthOfLongestSubstring(String s) {
        int n = s.length(), best = 0;

        for (int i = 0; i < n; i++) {            // Step 1: har start i
            boolean[] seen = new boolean[256];   // s[i..j] me kaunse chars hain
            for (int j = i; j < n; j++) {
                if (seen[s.charAt(j)]) break;   // Step 2: repeat → is start se aage nahi
                seen[s.charAt(j)] = true;
                best = Math.max(best, j - i + 1);   // length update
            }
        }

        return best;
    }
}
