class Solution {
public:
    string postToPre(string s) {
        stack<string> st;
        for (char c : s) {                                            // read postfix from the left
            if (isalnum(c)) st.push(string(1, c));
            else {
                string b = st.top(); st.pop();                        // first pop = RIGHT operand
                string a = st.top(); st.pop();
                st.push(string(1, c) + a + b);                        // operator goes first
            }
        }
        return st.top();
    }
};
