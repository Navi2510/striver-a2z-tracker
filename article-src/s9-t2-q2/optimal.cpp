class Solution {
public:
    string preToInfix(string s) {
        stack<string> st;

        for (int i = (int)s.size() - 1; i >= 0; i--) {   // Step 1: prefix ko right se padho
            char c = s[i];
            if (isalnum(c))
                st.push(string(1, c));   // operand → stack
            else {
                string a = st.top();   // Step 2: operator → do pop (pehla = left)
                st.pop();
                string b = st.top();
                st.pop();

                st.push("(" + a + c + b + ")");   // Step 3: "(" + left + op + right + ")" push
            }
        }

        return st.top();   // Step 4: akela bacha = answer
    }
};
