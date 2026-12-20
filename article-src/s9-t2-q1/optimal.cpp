class Solution {
public:
    int prec(char c) {
        if (c == '^') return 3;
        if (c == '*' || c == '/') return 2;
        if (c == '+' || c == '-') return 1;
        return -1;                                 // '(' or not an operator
    }
    string infixToPostfix(string s) {
        string ans;
        stack<char> st;
        for (char c : s) {
            if (isalnum(c)) ans += c;                                 // operand: straight to output
            else if (c == '(') st.push(c);
            else if (c == ')') {
                while (st.top() != '(') { ans += st.top(); st.pop(); }   // flush the bracket
                st.pop();                                             // drop '('
            } else {
                // pop operators that must run first: higher precedence, or equal and left-associative
                while (!st.empty() && (prec(st.top()) > prec(c) || (prec(st.top()) == prec(c) && c != '^'))) {
                    ans += st.top(); st.pop();
                }
                st.push(c);
            }
        }
        while (!st.empty()) { ans += st.top(); st.pop(); }
        return ans;
    }
};
