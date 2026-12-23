import java.util.*;

class Solution {
    public String postToPre(String s) {
        Stack<String> st = new Stack<>();

        for (char c : s.toCharArray()) {   // Step 1: postfix ko left se padho
            // operand → stack
            if (Character.isLetterOrDigit(c))
                st.push(String.valueOf(c));
            else {
                String b = st.pop(), a = st.pop();   // Step 2: operator → do pop (pehla = RIGHT)

                st.push(c + a + b);   // Step 3: op + left + right push (operator first)
            }
        }

        return st.peek();   // Step 4: answer
    }
}
