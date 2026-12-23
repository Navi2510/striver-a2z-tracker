class Solution {
    public boolean isIsomorphic(String s, String t) {
        int n = s.length();

        for (int i = 0; i < n; i++) {   // Step 1: har pair (i, j)
            for (int j = i + 1; j < n; j++) {
                boolean sameS = s.charAt(i) == s.charAt(j);   // s me equal?
                boolean sameT = t.charAt(i) == t.charAt(j);   // t me equal?

                if (sameS != sameT) return false;   // Step 2: ek me equal, dusre me nahi → false
            }
        }

        return true;
    }
}
