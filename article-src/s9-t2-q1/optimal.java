import java.util.*;

class Solution {
    private int prec(char c) {
        if (c == '^') return 3;   // precedence: ^ 3, * / 2, + - 1
        if (c == '*' || c == '/') return 2;
        if (c == '+' || c == '-') return 1;
        return -1;
    }

    public String infixToPostfix(String s) {
        StringBuilder ans = new StringBuilder();
        Stack<Character> st = new Stack<>();
        for (char c : s.toCharArray()) {
            if (Character.isLetterOrDigit(c))

                ans.append(c);   // Step 1: operand → seedha output
            else if (c == '(')
                st.push(c);   // "(" → stack

            else if (c == ')') {   // Step 2: ")" → "(" tak sab pop
                while (st.peek() != '(') ans.append(st.pop());
                st.pop();   // "(" hatao
            } else {
                // Step 3: jo pehle chalne chahiye (zyada strong, ya equal aur ^ nahi) unhe pop
                while (!st.isEmpty() && (prec(st.peek()) > prec(c) || (prec(st.peek()) == prec(c) && c != '^')))
                    ans.append(st.pop());
                st.push(c);   // phir khud push
            }
        }

        while (!st.isEmpty()) ans.append(st.pop());   // Step 4: bache operators
        return ans.toString();
    }
}
