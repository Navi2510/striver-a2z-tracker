class Solution {
    int bestL = 0, bestLen = 0;
    void expand(const string& s, int l, int r) {
        while (l >= 0 && r < (int)s.size() && s[l] == s[r]) {   // dono ends equal → bahar badhao
            l--;
            r++;
        }

        int len = r - l - 1;   // palindrome s[l+1..r-1]
        if (len > bestLen) {   // best update
            bestLen = len;
            bestL = l + 1;
        }
    }

public:
    string longestPalindrome(string s) {
        for (int c = 0; c < (int)s.size(); c++) {   // Step 1: har centre
            expand(s, c, c);                        // odd length: centre c pe
            expand(s, c, c + 1);                    // even length: c aur c+1 ke beech
        }

        return s.substr(bestL, bestLen);   // Step 2: best palindrome
    }
};
