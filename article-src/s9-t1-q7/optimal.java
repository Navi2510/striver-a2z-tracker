import java.util.*;

class Solution {
    public boolean isValid(String s) {
        Stack<Character> st = new Stack<>();
        for (char c : s.toCharArray()) {
            if (c == '(' || c == '[' || c == '{')

                st.push(c);   // Step 1: opening → stack me
            else {
                if (st.isEmpty()) return false;   // Step 2: closing aaya par kuch khula nahi
                char open = st.pop();             // sabse naya khula
                // type match nahi → false
                if ((c == ')' && open != '(') || (c == ']' && open != '[') || (c == '}' && open != '{'))
                    return false;
            }
        }

        return st.isEmpty();   // Step 3: kuch khula na bache
    }
}
