class Solution {
public:
    string reverseWords(string s) {
        vector<string> words;
        string cur;
        for (char c : s) {
            if (c == ' ') {
                if (!cur.empty()) { words.push_back(cur); cur.clear(); }
            } else cur += c;
        }
        if (!cur.empty()) words.push_back(cur);
        string ans;
        for (int i = (int) words.size() - 1; i >= 0; i--) {   // words from last to first
            ans += words[i];
            if (i > 0) ans += ' ';
        }
        return ans;
    }
};
