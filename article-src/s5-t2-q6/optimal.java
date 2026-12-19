class Solution {
    private int bestL = 0, bestLen = 0;

    // grow outward while both ends match
    private void expand(String s, int l, int r) {
        while (l >= 0 && r < s.length() && s.charAt(l) == s.charAt(r)) { l--; r++; }
        int len = r - l - 1;                          // palindrome is s[l+1..r-1]
        if (len > bestLen) { bestLen = len; bestL = l + 1; }
    }

    public String longestPalindrome(String s) {
        for (int c = 0; c < s.length(); c++) {
            expand(s, c, c);                          // odd length, centre at c
            expand(s, c, c + 1);                      // even length, centre between c and c+1
        }
        return s.substring(bestL, bestL + bestLen);
    }
}
