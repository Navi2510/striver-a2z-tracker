class Solution {
public:
    int prec(char c) {
        if (c == '^') return 3;
        if (c == '*' || c == '/') return 2;
        if (c == '+' || c == '-') return 1;
        return -1;                                 // '(' or not an operator
    }
    string infixToPrefix(string s) {
        // 1) reverse and swap brackets
        string r(s.rbegin(), s.rend());
        for (char& c : r) c = (c == '(') ? ')' : (c == ')') ? '(' : c;
        // 2) infix -> postfix on the reversed string (associativity flips)
        string ans;
        stack<char> st;
        for (char c : r) {
            if (isalnum(c)) ans += c;
            else if (c == '(') st.push(c);
            else if (c == ')') {
                while (st.top() != '(') { ans += st.top(); st.pop(); }
                st.pop();
            } else {
                // '^' pops equals now; + - * / pop only strictly higher
                while (!st.empty() && (prec(st.top()) > prec(c) || (prec(st.top()) == prec(c) && c == '^'))) {
                    ans += st.top(); st.pop();
                }
                st.push(c);
            }
        }
        while (!st.empty()) { ans += st.top(); st.pop(); }
        // 3) reverse the result
        reverse(ans.begin(), ans.end());
        return ans;
    }
};
