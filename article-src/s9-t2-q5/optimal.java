import java.util.*;

class Solution {
    public String postToInfix(String s) {
        Stack<String> st = new Stack<>();

        for (char c : s.toCharArray()) {   // Step 1: postfix ko left se padho
            // operand → stack
            if (Character.isLetterOrDigit(c))
                st.push(String.valueOf(c));
            else {
                String b = st.pop(), a = st.pop();   // Step 2: operator → do pop (pehla = RIGHT)

                st.push("(" + a + c + b + ")");   // Step 3: "(" + left + op + right + ")" push
            }
        }

        return st.peek();   // Step 4: answer
    }
}
