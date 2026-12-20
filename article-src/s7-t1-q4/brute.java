import java.util.*;

class Solution {
    public void sortStack(Stack<Integer> st) {
        List<Integer> vals = new ArrayList<>();
        while (!st.isEmpty()) vals.add(st.pop());     // empty the stack into a list
        Collections.sort(vals);                       // ascending
        for (int v : vals) st.push(v);                // push smallest first -> largest on top
    }
}
