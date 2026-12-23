import java.util.*;

class Solution {
    private int prec(char c) {
        if (c == '^') return 3;   // precedence
        if (c == '*' || c == '/') return 2;
        if (c == '+' || c == '-') return 1;
        return -1;
    }

    public String infixToPrefix(String s) {
        StringBuilder r = new StringBuilder();

        for (int i = s.length() - 1; i >= 0; i--) {   // Step 1: reverse + brackets swap
            char c = s.charAt(i);
            r.append(c == '(' ? ')' : c == ')' ? '('
                                               : c);
        }

        StringBuilder ans = new StringBuilder();
        Stack<Character> st = new Stack<>();
        for (char c : r.toString().toCharArray()) {
            if (Character.isLetterOrDigit(c))

                ans.append(c);   // Step 2: reversed pe infix → postfix: operand output me
            else if (c == '(')
                st.push(c);
            else if (c == ')') {   // ")" → "(" tak pop
                while (st.peek() != '(') ans.append(st.pop());
                st.pop();
            } else {
                // tie rule ulta: sirf ^ equal pe pop
                while (!st.isEmpty() && (prec(st.peek()) > prec(c) || (prec(st.peek()) == prec(c) && c == '^')))
                    ans.append(st.pop());
                st.push(c);
            }
        }
        while (!st.isEmpty()) ans.append(st.pop());

        return ans.reverse().toString();   // Step 3: result reverse = prefix
    }
}
