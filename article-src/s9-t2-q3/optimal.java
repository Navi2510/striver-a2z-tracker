import java.util.*;

class Solution {
    public String preToPost(String s) {
        Stack<String> st = new Stack<>();
        for (int i = s.length() - 1; i >= 0; i--) {                   // read prefix from the right
            char c = s.charAt(i);
            if (Character.isLetterOrDigit(c)) st.push(String.valueOf(c));
            else {
                String a = st.pop(), b = st.pop();                    // left, right
                st.push(a + b + c);                                   // operator goes last
            }
        }
        return st.peek();
    }
}
