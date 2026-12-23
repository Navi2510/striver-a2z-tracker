class Solution {
    bool isPal(const string& s, int l, int r) {
        while (l < r)
            if (s[l++] != s[r--]) return false;   // dono ends compare karte andar aao
        return true;
    }

public:
    string longestPalindrome(string s) {
        int n = s.size(), bestL = 0, bestLen = 1;

        for (int i = 0; i < n; i++) {   // Step 1: har start i

            for (int j = i + bestLen; j < n; j++) {   // Step 2: sirf best se lambe end j
                if (isPal(s, i, j)) {                 // palindrome → naya best
                    bestL = i;
                    bestLen = j - i + 1;
                }
            }
        }

        return s.substr(bestL, bestLen);
    }
};
