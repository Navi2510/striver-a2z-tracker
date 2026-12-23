class Solution {
public:
    string reverseWords(string s) {
        stringstream ss(s);
        string w, ans;

        while (ss >> w) {   // Step 1: words me todo

            reverse(w.begin(), w.end());    // Step 2: har word ulta karke jodo
            if (!ans.empty()) ans += ' ';   // beech me space
            ans += w;
        }

        return ans;
    }
};
