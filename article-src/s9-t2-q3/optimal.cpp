class Solution {
public:
    string preToPost(string s) {
        stack<string> st;
        for (int i = (int)s.size() - 1; i >= 0; i--) {   // Step 1: prefix ko right se padho
            char c = s[i];
            if (isalnum(c)) st.push(string(1, c));   // operand → stack
            else {
                string a = st.top(); st.pop();   // Step 2: operator → do pop (pehla = left)
                string b = st.top(); st.pop();
                st.push(a + b + c);   // Step 3: left + right + op push (operator last)
            }
        }
        return st.top();   // Step 4: akela bacha = answer
    }
};
