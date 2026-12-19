class Solution {
public:
    string removeOuterParentheses(string s) {
        string ans;
        int balance = 0, start = 0;
        for (int i = 0; i < (int) s.size(); i++) {
            balance += (s[i] == '(') ? 1 : -1;
            if (balance == 0) {                       // s[start..i] is one primitive part
                ans += s.substr(start + 1, i - start - 1);   // keep everything except its outer pair
                start = i + 1;
            }
        }
        return ans;
    }
};
