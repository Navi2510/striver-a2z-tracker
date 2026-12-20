class Solution {
public:
    string preToPost(string s) {
        stack<string> st;
        for (int i = (int)s.size() - 1; i >= 0; i--) {               // read prefix from the right
            char c = s[i];
            if (isalnum(c)) st.push(string(1, c));
            else {
                string a = st.top(); st.pop();                        // left
                string b = st.top(); st.pop();                        // right
                st.push(a + b + c);                                   // operator goes last
            }
        }
        return st.top();
    }
};
