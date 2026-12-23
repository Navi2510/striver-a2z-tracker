class Solution {
public:
    string postToPre(string s) {
        stack<string> st;

        for (char c : s) {   // Step 1: postfix ko left se padho
            if (isalnum(c))
                st.push(string(1, c));   // operand → stack
            else {
                string b = st.top();   // Step 2: operator → do pop (pehla = RIGHT)
                st.pop();
                string a = st.top();
                st.pop();

                st.push(string(1, c) + a + b);   // Step 3: op + left + right push (operator first)
            }
        }

        return st.top();   // Step 4: answer
    }
};
