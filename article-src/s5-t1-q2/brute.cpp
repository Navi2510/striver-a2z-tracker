class Solution {
public:
    string reverseWords(string s) {
        vector<string> words;
        string cur;
        for (char c : s) {
            if (c == ' ') {   // Step 1: space → current word khatam (khaali ho to ignore)
                if (!cur.empty()) {
                    words.push_back(cur);
                    cur.clear();
                }
            } else cur += c;   // letter → word me jodo
        }

        if (!cur.empty()) words.push_back(cur);   // last word
        string ans;

        for (int i = (int)words.size() - 1; i >= 0; i--) {   // Step 2: last se pehle tak join
            ans += words[i];
            if (i > 0) ans += ' ';   // beech me ek space
        }

        return ans;
    }
};
