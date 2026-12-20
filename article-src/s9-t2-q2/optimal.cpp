class Solution {
public:
    string preToInfix(string s) {
        stack<string> st;
        for (int i = (int)s.size() - 1; i >= 0; i--) {               // read prefix from the right
            char c = s[i];
            if (isalnum(c)) st.push(string(1, c));
            else {
                string a = st.top(); st.pop();                        // first pop = left operand
                string b = st.top(); st.pop();
                st.push("(" + a + c + b + ")");
            }
        }
        return st.top();
    }
};
