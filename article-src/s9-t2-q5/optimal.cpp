class Solution {
public:
    string postToInfix(string s) {
        stack<string> st;
        for (char c : s) {
            if (isalnum(c)) st.push(string(1, c));
            else {
                string b = st.top(); st.pop();                        // right
                string a = st.top(); st.pop();                        // left
                st.push("(" + a + c + b + ")");
            }
        }
        return st.top();
    }
};
