class Solution {
    public boolean isIsomorphic(String s, String t) {
        int n = s.length();
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                boolean sameS = s.charAt(i) == s.charAt(j);
                boolean sameT = t.charAt(i) == t.charAt(j);
                if (sameS != sameT) return false;     // equal in one string but not the other
            }
        }
        return true;
    }
}
