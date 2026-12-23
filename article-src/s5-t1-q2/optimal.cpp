class Solution {
public:
    string reverseWords(string s) {
        string ans;

        int i = (int)s.size() - 1;   // Step 1: right end se
        while (i >= 0) {
            while (i >= 0 && s[i] == ' ') i--;   // Step 2: spaces skip
            if (i < 0) break;                    // khatam
            int end = i;                         // word ka last char
            while (i >= 0 && s[i] != ' ') i--;   // word ke pehle tak left chalo
            if (!ans.empty()) ans += ' ';        // pehle word ke baad space

            ans += s.substr(i + 1, end - i);   // Step 3: word s[i+1..end] jodo
        }

        return ans;
    }
};
