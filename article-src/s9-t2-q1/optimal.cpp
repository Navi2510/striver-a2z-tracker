class Solution {
public:
    int prec(char c) {
        if (c == '^') return 3;   // precedence: ^ 3, * / 2, + - 1
        if (c == '*' || c == '/') return 2;
        if (c == '+' || c == '-') return 1;
        return -1;
    }

    string infixToPostfix(string s) {
        string ans;
        stack<char> st;
        for (char c : s) {
            if (isalnum(c))

                ans += c;   // Step 1: operand → seedha output
            else if (c == '(')
                st.push(c);   // "(" → stack

            else if (c == ')') {            // Step 2: ")" → "(" tak sab pop
                while (st.top() != '(') {   // "(" hatao
                    ans += st.top();
                    st.pop();
                }

                st.pop();
            } else {
                // Step 3: jo pehle chalne chahiye (zyada strong, ya equal aur ^ nahi) unhe pop
                while (!st.empty() && (prec(st.top()) > prec(c) || (prec(st.top()) == prec(c) && c != '^'))) {
                    ans += st.top();
                    st.pop();
                }

                st.push(c);   // phir khud push
            }
        }

        while (!st.empty()) {   // Step 4: bache operators
            ans += st.top();
            st.pop();
        }

        return ans;
    }
};
