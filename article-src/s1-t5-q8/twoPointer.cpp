class Solution {
public:
    bool isPalindrome(string s) {
        int l = 0, r = (int)s.size() - 1;   // Step 1: l start pe, r end pe

        while (l < r) {                                           // Step 2: jab tak mile nahi
            while (l < r && !isalnum((unsigned char)s[l])) l++;   // l pe space/comma → skip
            while (l < r && !isalnum((unsigned char)s[r])) r--;   // r pe junk → skip
            // lowercase me alag → palindrome nahi
            if (tolower((unsigned char)s[l]) != tolower((unsigned char)s[r])) return false;
            l++;   // dono andar ki taraf
            r--;
        }

        return true;   // Step 3: sab match
    }
};
