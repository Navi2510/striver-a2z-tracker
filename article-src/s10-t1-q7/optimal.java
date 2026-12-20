import java.util.*;

class Solution {
    public int numberOfSubstrings(String s) {
        int[] last = {-1, -1, -1};                         // last index of a, b, c
        int cnt = 0;
        for (int r = 0; r < s.length(); r++) {
            last[s.charAt(r) - 'a'] = r;
            int mn = Math.min(last[0], Math.min(last[1], last[2]));
            cnt += mn + 1;                                 // starts 0..mn all contain a, b, c (ending at r)
        }
        return cnt;
    }
}
