class Solution {
public:
    bool isValid(string s) {
        stack<char> st;
        for (char c : s) {
            if (c == '(' || c == '[' || c == '{') st.push(c);   // opening: wait for its partner
            else {
                if (st.empty()) return false;      // closing with nothing open
                char open = st.top(); st.pop();
                if ((c == ')' && open != '(') || (c == ']' && open != '[') || (c == '}' && open != '{'))
                    return false;                  // wrong type
            }
        }
        return st.empty();                         // nothing left unclosed
    }
};
