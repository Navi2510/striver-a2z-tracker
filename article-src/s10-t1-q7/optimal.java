import java.util.*;

class Solution {
    public int numberOfSubstrings(String s) {
        int[] last = {-1, -1, -1};   // a, b, c ka last index
        int cnt = 0;

        for (int r = 0; r < s.length(); r++) {   // Step 1: har end r
            last[s.charAt(r) - 'a'] = r;         // is char ka last update

            int mn = Math.min(last[0], Math.min(last[1], last[2]));   // Step 2: teeno me sabse purana last = mn
            cnt += mn + 1;                                            // starts 0..mn sab me a, b, c (r pe khatam) → mn + 1
        }

        return cnt;
    }
}
