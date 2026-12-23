class Solution {
    private boolean isPal(String s, int l, int r) {
        // dono ends compare karte andar aao
        while (l < r)
            if (s.charAt(l++) != s.charAt(r--)) return false;
        return true;
    }

    public String longestPalindrome(String s) {
        int n = s.length(), bestL = 0, bestLen = 1;

        for (int i = 0; i < n; i++) {   // Step 1: har start i

            for (int j = i + bestLen; j < n; j++) {   // Step 2: sirf best se lambe end j
                if (isPal(s, i, j)) {                 // palindrome → naya best
                    bestL = i;
                    bestLen = j - i + 1;
                }
            }
        }

        return s.substring(bestL, bestL + bestLen);
    }
}
