class Solution {
public:
    string removeOuterParentheses(string s) {
        string ans;
        int depth = 0;
        for (char c : s) {
            if (c == '(') {
                if (depth > 0) ans += c;              // not the outermost opening
                depth++;
            } else {
                depth--;
                if (depth > 0) ans += c;              // not the outermost closing
            }
        }
        return ans;
    }
};
