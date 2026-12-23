import java.util.*;

class Solution {
    public String preToInfix(String s) {
        Stack<String> st = new Stack<>();

        for (int i = s.length() - 1; i >= 0; i--) {   // Step 1: prefix ko right se padho
            char c = s.charAt(i);
            // operand → stack
            if (Character.isLetterOrDigit(c))
                st.push(String.valueOf(c));
            else {
                String a = st.pop(), b = st.pop();   // Step 2: operator → do pop (pehla = left)

                st.push("(" + a + c + b + ")");   // Step 3: "(" + left + op + right + ")" push
            }
        }

        return st.peek();   // Step 4: akela bacha = answer
    }
}
