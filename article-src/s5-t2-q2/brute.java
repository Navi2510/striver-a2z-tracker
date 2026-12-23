import java.util.*;

class Solution {
    public int maxDepth(String s) {
        Deque<Character> st = new ArrayDeque<>();
        int ans = 0;
        for (char c : s.toCharArray()) {
            if (c == '(') {   // Step 1: '(' → push
                st.push(c);
                ans = Math.max(ans, st.size());   // stack size = abhi ki depth
            } else if (c == ')')
                st.pop();   // ')' → pop
        }

        return ans;
    }
}
