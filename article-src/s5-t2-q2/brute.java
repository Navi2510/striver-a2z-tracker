import java.util.*;

class Solution {
    public int maxDepth(String s) {
        Deque<Character> st = new ArrayDeque<>();
        int ans = 0;
        for (char c : s.toCharArray()) {
            if (c == '(') {
                st.push(c);
                ans = Math.max(ans, st.size());       // open brackets right now = depth
            } else if (c == ')') st.pop();
        }
        return ans;
    }
}
