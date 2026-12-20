import java.util.*;

class Solution {
    public boolean isValid(String s) {
        Stack<Character> st = new Stack<>();
        for (char c : s.toCharArray()) {
            if (c == '(' || c == '[' || c == '{') st.push(c);   // opening: wait for its partner
            else {
                if (st.isEmpty()) return false;    // closing with nothing open
                char open = st.pop();
                if ((c == ')' && open != '(') || (c == ']' && open != '[') || (c == '}' && open != '{'))
                    return false;                  // wrong type
            }
        }
        return st.isEmpty();                       // nothing left unclosed
    }
}
