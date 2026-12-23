import java.util.*;

class Solution {
    public List<String> generateBinaryStrings(int n) {
        List<String> ans = new ArrayList<>();

        for (int mask = 0; mask < (1 << n); mask++) {   // Step 1: saari 2^n strings
            StringBuilder s = new StringBuilder();
            // mask ko bits me
            for (int b = n - 1; b >= 0; b--) s.append((mask >> b & 1) == 1 ? '1' : '0');

            if (!s.toString().contains("11")) ans.add(s.toString());   // Step 2: "11" na ho to rakho
        }

        return ans;
    }
}
