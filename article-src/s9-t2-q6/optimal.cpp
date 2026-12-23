class Solution {
public:
    int prec(char c) {
        if (c == '^') return 3;   // precedence
        if (c == '*' || c == '/') return 2;
        if (c == '+' || c == '-') return 1;
        return -1;
    }

    string infixToPrefix(string s) {
        string r(s.rbegin(), s.rend());

        for (char& c : r) c = (c == '(') ? ')' : (c == ')') ? '('

                                                            : c;   // Step 1: reverse + brackets swap
        string ans;
        stack<char> st;
        for (char c : r) {
            if (isalnum(c))

                ans += c;   // Step 2: reversed pe infix → postfix: operand output me
            else if (c == '(')
                st.push(c);
            else if (c == ')') {   // ")" → "(" tak pop
                while (st.top() != '(') {
                    ans += st.top();
                    st.pop();
                }

                st.pop();
            } else {
                // tie rule ulta: sirf ^ equal pe pop
                while (!st.empty() && (prec(st.top()) > prec(c) || (prec(st.top()) == prec(c) && c == '^'))) {
                    ans += st.top();
                    st.pop();
                }

                st.push(c);
            }
        }
        while (!st.empty()) {
            ans += st.top();
            st.pop();
        }

        reverse(ans.begin(), ans.end());   // Step 3: result reverse = prefix
        return ans;
    }
};
