class Solution {
public:
    bool isValid(string s) {
        stack<char> st;
        for (char c : s) {
            if (c == '(' || c == '[' || c == '{')

                st.push(c);   // Step 1: opening → stack me
            else {
                if (st.empty()) return false;   // Step 2: closing aaya par kuch khula nahi
                char open = st.top();           // sabse naya khula
                st.pop();
                // type match nahi → false
                if ((c == ')' && open != '(') || (c == ']' && open != '[') || (c == '}' && open != '{'))
                    return false;
            }
        }

        return st.empty();   // Step 3: kuch khula na bache
    }
};
