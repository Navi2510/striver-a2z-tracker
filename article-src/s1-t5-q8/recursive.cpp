class Solution {
    bool check(const string& s, int i) {
        int n = s.size();

        if (i >= n / 2) return true;              // Step 3a: base case: saare pairs match
        if (s[i] != s[n - i - 1]) return false;   // i aur uska mirror alag → false
        return check(s, i + 1);                   // andar wala part check
    }

public:
    bool isPalindrome(string s) {
        string t;

        // Step 1: sirf letters/digits lowercase me rakho
        for (char c : s) {
            if (isalnum((unsigned char)c)) t += tolower((unsigned char)c);
        }

        return check(t, 0);   // Step 2: index 0 se compare shuru
    }
};
