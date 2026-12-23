class Solution {
    private int bestL = 0, bestLen = 0;

    private void expand(String s, int l, int r) {
        // dono ends equal → bahar badhao
        while (l >= 0 && r < s.length() && s.charAt(l) == s.charAt(r)) {
            l--;
            r++;
        }

        int len = r - l - 1;   // palindrome s[l+1..r-1]
        if (len > bestLen) {   // best update
            bestLen = len;
            bestL = l + 1;
        }
    }

    public String longestPalindrome(String s) {
        for (int c = 0; c < s.length(); c++) {   // Step 1: har centre
            expand(s, c, c);                     // odd length: centre c pe
            expand(s, c, c + 1);                 // even length: c aur c+1 ke beech
        }

        return s.substring(bestL, bestL + bestLen);   // Step 2: best palindrome
    }
}
