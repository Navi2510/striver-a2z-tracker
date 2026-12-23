import java.util.*;

class Solution {
    public void reverseStack(Stack<Integer> st) {
        List<Integer> vals = new ArrayList<>();

        while (!st.isEmpty()) vals.add(st.pop());   // Step 1: sab pop (top pehle)

        for (int v : vals) st.push(v);   // Step 2: purana top pehle push → neeche
    }
}
