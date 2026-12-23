class Solution {
public:
    string postToInfix(string s) {
        stack<string> st;

        for (char c : s) {   // Step 1: postfix ko left se padho
            if (isalnum(c))
                st.push(string(1, c));   // operand → stack
            else {
                string b = st.top();   // Step 2: operator → do pop (pehla = RIGHT)
                st.pop();
                string a = st.top();
                st.pop();

                st.push("(" + a + c + b + ")");   // Step 3: "(" + left + op + right + ")" push
            }
        }

        return st.top();   // Step 4: answer
    }
};
