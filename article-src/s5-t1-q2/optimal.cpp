class Solution {
public:
    string reverseWords(string s) {
        string ans;
        int i = (int) s.size() - 1;
        while (i >= 0) {
            while (i >= 0 && s[i] == ' ') i--;        // skip spaces
            if (i < 0) break;
            int end = i;                              // last char of a word
            while (i >= 0 && s[i] != ' ') i--;        // move to the char before the word
            if (!ans.empty()) ans += ' ';
            ans += s.substr(i + 1, end - i);          // the word s[i+1..end]
        }
        return ans;
    }
};
