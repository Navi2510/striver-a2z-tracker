import java.util.*;

class Solution {
    public void sortStack(Stack<Integer> st) {
        List<Integer> vals = new ArrayList<>();

        while (!st.isEmpty()) vals.add(st.pop());   // Step 1: sab list me

        Collections.sort(vals);   // Step 2: sort

        for (int v : vals) st.push(v);   // Step 3: chhota pehle push → bada upar
    }
}
