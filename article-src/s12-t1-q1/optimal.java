import java.util.*;

class Solution {
    public int findContentChildren(int[] g, int[] s) {
        // Step 1: dono sort
        Arrays.sort(g);
        Arrays.sort(s);
        int l = 0, r = 0;   // l = cookie, r = bachcha

        // Step 2: cookie fit ho to bachcha khush, warna agla cookie
        while (l < s.length && r < g.length) {
            if (s[l] >= g[r]) r++;   // ye bachcha khush
            l++;                     // cookie use ho gaya ya chhota tha
        }

        // Step 3: kitne bachche aage badhe = khush bachche
        return r;
    }
}
