import java.util.*;

class Solution {
    public String postToPre(String s) {
        Stack<String> st = new Stack<>();
        for (char c : s.toCharArray()) {                              // read postfix from the left
            if (Character.isLetterOrDigit(c)) st.push(String.valueOf(c));
            else {
                String b = st.pop(), a = st.pop();                    // first pop = RIGHT operand
                st.push(c + a + b);                                   // operator goes first
            }
        }
        return st.peek();
    }
}
