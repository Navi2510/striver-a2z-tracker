import java.util.*;

class Solution {
    public int numberOfSubstrings(String s) {
        int n = s.length(), cnt = 0;
        for (int i = 0; i < n; i++) {
            int[] seen = new int[3];
            for (int j = i; j < n; j++) {
                seen[s.charAt(j) - 'a'] = 1;
                if (seen[0] + seen[1] + seen[2] == 3) {    // s[i..j] has a, b, c
                    cnt += n - j;                          // so does every longer one from i
                    break;
                }
            }
        }
        return cnt;
    }
}
