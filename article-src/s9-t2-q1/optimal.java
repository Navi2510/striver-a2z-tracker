import java.util.*;

class Solution {
    private int prec(char c) {
        if (c == '^') return 3;
        if (c == '*' || c == '/') return 2;
        if (c == '+' || c == '-') return 1;
        return -1;                                 // '(' or not an operator
    }
    public String infixToPostfix(String s) {
        StringBuilder ans = new StringBuilder();
        Stack<Character> st = new Stack<>();
        for (char c : s.toCharArray()) {
            if (Character.isLetterOrDigit(c)) ans.append(c);          // operand: straight to output
            else if (c == '(') st.push(c);
            else if (c == ')') {
                while (st.peek() != '(') ans.append(st.pop());        // flush the bracket
                st.pop();                                             // drop '('
            } else {
                // pop operators that must run first: higher precedence, or equal and left-associative
                while (!st.isEmpty() && (prec(st.peek()) > prec(c) || (prec(st.peek()) == prec(c) && c != '^')))
                    ans.append(st.pop());
                st.push(c);
            }
        }
        while (!st.isEmpty()) ans.append(st.pop());
        return ans.toString();
    }
}
