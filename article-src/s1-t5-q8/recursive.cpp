class Solution {
    bool check(const string& s, int i) {
        int n = s.size();
        if (i >= n / 2) return true;                  // all pairs matched
        if (s[i] != s[n - i - 1]) return false;
        return check(s, i + 1);                       // check the inner part
    }
public:
    bool isPalindrome(string s) {
        string t;
        for (char c : s) {
            if (isalnum((unsigned char)c)) t += tolower((unsigned char)c);
        }
        return check(t, 0);
    }
};
