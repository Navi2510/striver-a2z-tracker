class Solution {
public:
    string reverseWords(string s) {
        stringstream ss(s);
        string w, ans;
        while (ss >> w) {
            reverse(w.begin(), w.end());              // reversed copy of each word
            if (!ans.empty()) ans += ' ';
            ans += w;
        }
        return ans;
    }
};
