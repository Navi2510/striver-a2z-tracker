class Solution {
public:
    bool isValid(string s) {
        stack<char> st;
        for (char c : s) {
            if (c == '(' || c == '[' || c == '{') st.push(c);   // Step 1: opening → stack me
            else {
                if (st.empty()) return false;   // Step 2: closing aaya par kuch khula nahi
                char open = st.top(); st.pop();   // sabse naya khula
                if ((c == ')' && open != '(') || (c == ']' && open != '[') || (c == '}' && open != '{'))   // type match nahi → false
                    return false;
            }
        }
        return st.empty();   // Step 3: kuch khula na bache
    }
};
