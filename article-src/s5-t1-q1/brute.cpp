class Solution {
public:
    string removeOuterParentheses(string s) {
        string ans;

        int balance = 0, start = 0;   // Step 1: balance aur current part ka start
        for (int i = 0; i < (int)s.size(); i++) {
            balance += (s[i] == '(') ? 1 : -1;   // '(' → +1, ')' → -1

            if (balance == 0) {                              // Step 2: balance 0 → s[start..i] ek part
                ans += s.substr(start + 1, i - start - 1);   // bahar wala pair chhod ke andar ka rakho
                start = i + 1;                               // agla part yahan se
            }
        }

        return ans;
    }
};
