class Solution {
    private boolean isPal(String s, int l, int r) {
        while (l < r) if (s.charAt(l++) != s.charAt(r--)) return false;
        return true;
    }

    public String longestPalindrome(String s) {
        int n = s.length(), bestL = 0, bestLen = 1;
        for (int i = 0; i < n; i++) {
            for (int j = i + bestLen; j < n; j++) {   // only longer than the best so far
                if (isPal(s, i, j)) { bestL = i; bestLen = j - i + 1; }
            }
        }
        return s.substring(bestL, bestL + bestLen);
    }
}
