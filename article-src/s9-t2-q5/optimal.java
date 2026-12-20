import java.util.*;

class Solution {
    public String postToInfix(String s) {
        Stack<String> st = new Stack<>();
        for (char c : s.toCharArray()) {
            if (Character.isLetterOrDigit(c)) st.push(String.valueOf(c));
            else {
                String b = st.pop(), a = st.pop();                    // right then left
                st.push("(" + a + c + b + ")");
            }
        }
        return st.peek();
    }
}
