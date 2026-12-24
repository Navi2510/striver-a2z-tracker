class Solution {
public:
    bool checkValidString(string s) {
        return f(s, 0, 0);
    }

    bool f(const string& s, int i, int open) {
        // Step 1: close zyada ho gaye → galat
        if (open < 0) return false;

        // Step 2: end pe sab band hone chahiye
        if (i == (int)s.size()) return open == 0;

        // Step 3: char ke hisaab se aage
        if (s[i] == '(') return f(s, i + 1, open + 1);
        if (s[i] == ')') return f(s, i + 1, open - 1);

        // Step 4: '*' → teeno try karo: '(' , ')' , khaali
        return f(s, i + 1, open + 1) || f(s, i + 1, open - 1) || f(s, i + 1, open);
    }
};
