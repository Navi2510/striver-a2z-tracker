import java.util.*;

class Solution {
    private int prec(char c) {
        if (c == '^') return 3;
        if (c == '*' || c == '/') return 2;
        if (c == '+' || c == '-') return 1;
        return -1;                                 // '(' or not an operator
    }
    public String infixToPrefix(String s) {
        // 1) reverse and swap brackets
        StringBuilder r = new StringBuilder();
        for (int i = s.length() - 1; i >= 0; i--) {
            char c = s.charAt(i);
            r.append(c == '(' ? ')' : c == ')' ? '(' : c);
        }
        // 2) infix -> postfix on the reversed string (associativity flips)
        StringBuilder ans = new StringBuilder();
        Stack<Character> st = new Stack<>();
        for (char c : r.toString().toCharArray()) {
            if (Character.isLetterOrDigit(c)) ans.append(c);
            else if (c == '(') st.push(c);
            else if (c == ')') {
                while (st.peek() != '(') ans.append(st.pop());
                st.pop();
            } else {
                // '^' pops equals now; + - * / pop only strictly higher
                while (!st.isEmpty() && (prec(st.peek()) > prec(c) || (prec(st.peek()) == prec(c) && c == '^')))
                    ans.append(st.pop());
                st.push(c);
            }
        }
        while (!st.isEmpty()) ans.append(st.pop());
        // 3) reverse the result
        return ans.reverse().toString();
    }
}
