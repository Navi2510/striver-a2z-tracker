import java.util.*;

class Solution {
    public int leastInterval(char[] tasks, int n) {
        int[] cnt = new int[26];

        for (char c : tasks) cnt[c - 'A']++;   // Step 1: har task ka count
        int maxF = 0, countMax = 0;

        for (int c : cnt) maxF = Math.max(maxF, c);   // Step 2: sabse zyada frequency
        for (int c : cnt)
            if (c == maxF) countMax++;   // kitne tasks ki wahi frequency

        int frame = (maxF - 1) * (n + 1) + countMax;   // Step 3: (maxF-1) blocks of (n+1) + last row
        return Math.max(frame, tasks.length);          // idle na bache to bas tasks.length
    }
}
