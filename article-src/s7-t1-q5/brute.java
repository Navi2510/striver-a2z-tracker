import java.util.*;

class Solution {
    public void reverseStack(Stack<Integer> st) {
        List<Integer> vals = new ArrayList<>();
        while (!st.isEmpty()) vals.add(st.pop());     // top first
        for (int v : vals) st.push(v);                // old top goes in first -> ends at the bottom
    }
}
