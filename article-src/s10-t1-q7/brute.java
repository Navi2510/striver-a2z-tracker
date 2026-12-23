import java.util.*;

class Solution {
    public int numberOfSubstrings(String s) {
        int n = s.length(), cnt = 0;

        for (int i = 0; i < n; i++) {   // Step 1: har start
            int[] seen = new int[3];
            for (int j = i; j < n; j++) {
                seen[s.charAt(j) - 'a'] = 1;   // char mark

                if (seen[0] + seen[1] + seen[2] == 3) {   // Step 2: a, b, c sab mil gaye
                    cnt += n - j;                         // is start se har lamba substring bhi valid
                    break;
                }
            }
        }

        return cnt;
    }
}
