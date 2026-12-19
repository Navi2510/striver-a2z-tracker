class Solution {
public:
    string reverseWords(string s) {
        int n = s.size(), start = 0;
        for (int i = 0; i <= n; i++) {
            if (i == n || s[i] == ' ') {              // a word ends at i - 1
                reverse(s.begin() + start, s.begin() + i);   // reverse in place
                start = i + 1;
            }
        }
        return s;
    }
};
